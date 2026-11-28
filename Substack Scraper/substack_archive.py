#!/usr/bin/env python3
"""
substack_archive.py - download the Substacks you subscribe to and index them
for full-text search.

Commands
  subs                      list the publications you're subscribed to
  sync [--pub NAME ...]     download new posts (all subscriptions by default)
  search "query"            full-text search across everything downloaded
  stats                     counts per publication
  browse                    build (and open) a local, offline-friendly index page
  theme                     pull each publication's real Substack styling for offline posts

Auth: paid posts need your Substack login cookie. Put the value of the
`substack.sid` cookie in cookie.txt next to this script (or in the
SUBSTACK_SID environment variable). Without it, only free posts come down
in full, and paid posts are saved as previews and retried on the next sync.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
import webbrowser
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import requests
from markdownify import markdownify as html_to_md

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = HERE / "archive"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) substack-archive/1.0"
PAGE_SIZE = 20          # archive API rejects large limits
REQUEST_DELAY = 1.0     # seconds between requests; be polite


# --------------------------------------------------------------------------- HTTP

class Client:
    def __init__(self, sid: str | None, delay: float = REQUEST_DELAY):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = USER_AGENT
        self.s.headers["Accept"] = "application/json"
        self.authed = bool(sid)
        if sid:
            # Valid on substack.com and every *.substack.com subdomain.
            self.s.cookies.set("substack.sid", sid, domain=".substack.com")
        self.delay = delay
        self._last = 0.0

    def get(self, url: str, params: dict | None = None, *, raw: bool = False):
        for attempt in range(6):
            wait = self.delay - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()
            try:
                r = self.s.get(url, params=params, timeout=30)
            except requests.RequestException as e:
                backoff = 2 ** attempt * 2
                print(f"  network error ({e.__class__.__name__}), retrying in {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            if r.status_code == 429 or r.status_code >= 500:
                backoff = int(r.headers.get("Retry-After", 0)) or 2 ** attempt * 5
                print(f"  HTTP {r.status_code}, backing off {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            r.raise_for_status()
            return r if raw else r.json()
        raise RuntimeError(f"gave up on {url}")


def load_sid() -> str | None:
    sid = os.environ.get("SUBSTACK_SID")
    if not sid:
        f = HERE / "cookie.txt"
        if f.exists():
            sid = f.read_text(encoding="utf-8").strip()
    if sid and sid.startswith("substack.sid="):
        sid = sid.split("=", 1)[1]
    return sid or None


# --------------------------------------------------------------------- publications

def pub_base(subdomain: str) -> str:
    # Always use the *.substack.com host, even for custom-domain pubs, so the
    # login cookie applies.
    return f"https://{subdomain}.substack.com"


def normalize_pub(arg: str, c: Client | None = None) -> str:
    """Accept 'name', 'name.substack.com', a custom domain, or a URL; return the subdomain."""
    arg = arg.strip()
    if "://" in arg:
        arg = urlparse(arg).netloc
    arg = arg.split("/")[0].lower()
    if arg.endswith(".substack.com"):
        return arg[: -len(".substack.com")]
    if "." not in arg:
        return arg
    # Custom domain: the homepage embeds the publication's substack subdomain.
    if c is None:
        raise SystemExit(f"'{arg}' is a custom domain; pass the substack subdomain instead.")
    html = c.get(f"https://{arg}/", raw=True).text
    m = re.search(r'subdomain\\?"\s*:\s*\\?"([a-z0-9-]+)', html)
    if not m:
        raise SystemExit(f"couldn't work out the Substack subdomain for {arg}")
    return m.group(1)


def fetch_subscriptions(c: Client) -> list[dict]:
    if not c.authed:
        raise SystemExit("Listing subscriptions needs your login cookie (see cookie.txt in the README).")
    data = c.get("https://substack.com/api/v1/subscriptions", {"tvOnly": "false"})
    pubs = {p["id"]: p for p in data.get("publications", [])}
    out = []
    subs = data.get("subscriptions") or [{"publication_id": pid} for pid in pubs]
    for s in subs:
        p = pubs.get(s.get("publication_id"))
        if not p or not p.get("subdomain"):
            continue
        out.append({
            "subdomain": p["subdomain"],
            "name": p.get("name") or p["subdomain"],
            "custom_domain": p.get("custom_domain"),
            "membership": s.get("membership_state") or s.get("type") or "",
        })
    out.sort(key=lambda x: x["name"].lower())
    return out


# ------------------------------------------------------------------------- storage

SCHEMA = """
CREATE TABLE IF NOT EXISTS posts (
    id          INTEGER PRIMARY KEY,
    pub         TEXT NOT NULL,
    slug        TEXT NOT NULL,
    title       TEXT,
    subtitle    TEXT,
    authors     TEXT,
    post_date   TEXT,
    audience    TEXT,
    type        TEXT,
    url         TEXT,
    wordcount   INTEGER,
    access      TEXT,          -- 'full' or 'preview'
    path        TEXT,          -- markdown file, relative to the archive dir
    fetched_at  TEXT,
    category    TEXT          -- 'academic' or 'other', set manually
);
CREATE INDEX IF NOT EXISTS posts_pub_date ON posts(pub, post_date);
CREATE VIRTUAL TABLE IF NOT EXISTS posts_fts USING fts5(
    title, subtitle, authors, body,
    pub UNINDEXED,
    tokenize = 'porter unicode61'
);
"""


def open_db(out: Path) -> sqlite3.Connection:
    out.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(out / "index.db")
    db.executescript(SCHEMA)
    try:
        db.execute("ALTER TABLE posts ADD COLUMN category TEXT")
    except sqlite3.OperationalError:
        pass  # already there
    return db


def safe_name(s: str, maxlen: int = 80) -> str:
    s = re.sub(r"[^\w\-]+", "-", s, flags=re.UNICODE).strip("-")
    return s[:maxlen] or "untitled"


def is_preview(post: dict, body_text: str) -> bool:
    """Paywalled posts come back silently cut off, so compare against the stated word count."""
    if post.get("audience") in (None, "everyone"):
        return False
    if not body_text.strip():
        return True
    expected = post.get("wordcount") or 0
    got = len(re.findall(r"\w+", body_text))
    return bool(expected) and got < expected * 0.8


def download_images(c: Client, html: str, img_dir: Path, rel_prefix: str) -> str:
    """Save <img> sources locally and rewrite the HTML to point at them."""
    img_dir.mkdir(parents=True, exist_ok=True)

    def repl(m: re.Match) -> str:
        url = m.group(2)
        if not url.startswith("http"):
            return m.group(0)
        ext = Path(urlparse(url).path).suffix.lower()
        if ext not in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"):
            ext = ".jpg"
        name = hashlib.sha1(url.encode()).hexdigest()[:16] + ext
        dest = img_dir / name
        if not dest.exists():
            try:
                r = c.s.get(url, timeout=30)
                r.raise_for_status()
                dest.write_bytes(r.content)
            except requests.RequestException:
                return m.group(0)
        return f'{m.group(1)}{rel_prefix}{name}{m.group(3)}'

    # Drop srcset so the local src is used.
    html = re.sub(r'\s(?:data-)?srcset="[^"]*"', "", html)
    html = re.sub(r'(<img[^>]*?\ssrc=")([^"]+)(")', repl, html)
    # Substack wraps each image in a lightbox link to the full-size original; localize that too.
    html = re.sub(
        r'(<a[^>]*\sclass="[^"]*image-link[^"]*"[^>]*\shref=")'
        r'(https://(?:substackcdn\.com|substack-post-media\.s3\.amazonaws\.com)[^"]+)(")',
        repl, html,
    )
    return html


SHARED_DIR = "_shared"

# Hand-written additions on top of Substack's own CSS: resets, fallbacks, and a
# couple of elements (byline, code blocks) that Substack's bundle doesn't style
# via a stable, non-hashed class.
EXTRA_CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
.post-byline { color: var(--color-fg-secondary, #666); font-size: 14px; margin: 8px 0 24px; text-transform: capitalize; }
.post-byline .preview-flag { color: #a15c00; font-weight: 600; margin-left: 8px; }
.markup pre { background: rgba(0,0,0,0.05); padding: 12px 16px; overflow-x: auto; border-radius: 4px; }
.markup code { font-family: "Roboto Mono", monospace; }
.markup pre code { background: none; }
@media (max-width: 760px) { .container { width: 100% !important; padding: 0 16px; } }
"""

POST_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>__TITLE__</title>
<link rel="stylesheet" href="../_shared/framework.css" />
<link rel="stylesheet" href="../_shared/fonts/fonts.css" />
<link rel="stylesheet" href="theme.css" />
<style>__EXTRA_CSS__</style>
</head>
<body>
<div class="single-post-container">
  <div class="post">
    <div class="container">
      <div class="main typography use-theme-bg">
        <h1 class="post-title">__TITLE__</h1>
        __SUBTITLE__
        <div class="post-byline">__PUB__ &middot; __DATE__<span class="preview-flag">__PREVIEW_FLAG__</span></div>
        <div class="dt-post-body">
          <div class="available-content">
            <div class="body markup">
__BODY__
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
</body>
</html>
"""


def wrap_post_html(body_html: str, *, title: str, subtitle: str, pub: str, date: str, access: str) -> str:
    subtitle_html = f'<h3 class="subtitle">{escape_html(subtitle)}</h3>' if subtitle else ""
    return (POST_TEMPLATE
            .replace("__TITLE__", escape_html(title))
            .replace("__SUBTITLE__", subtitle_html)
            .replace("__PUB__", escape_html(pub.capitalize()))
            .replace("__DATE__", escape_html(date))
            .replace("__PREVIEW_FLAG__", "preview only" if access == "preview" else "")
            .replace("__EXTRA_CSS__", EXTRA_CSS)
            .replace("__BODY__", body_html))


THEME_PREFIX_RE = re.compile(r'<style data-pub-theme-prefix>(:root\{[^<]*\})</style>')
CSS_LINK_RE = re.compile(r'bundle/static/css/[a-zA-Z0-9_.-]+\.css|bundle/theme/main\.[a-f0-9]+\.css')
FONT_VAR_RE = re.compile(r"--font_family_(?:headings|body)_preset:\s*'([^']+)'")


def build_shared_style(c: Client, db: sqlite3.Connection, out: Path, refresh: bool = False) -> None:
    """Fetch each publication's real theme from Substack and build local, offline stylesheets."""
    shared = out / SHARED_DIR
    shared.mkdir(parents=True, exist_ok=True)
    fonts_dir = shared / "fonts"
    fonts_dir.mkdir(parents=True, exist_ok=True)

    pubs = [r[0] for r in db.execute("SELECT DISTINCT pub FROM posts")]
    if not pubs:
        raise SystemExit("no posts archived yet; run sync first")

    css_links: set[str] = set()
    font_families: set[str] = set()
    for pub in pubs:
        theme_path = out / pub / "theme.css"
        if theme_path.exists() and not refresh:
            existing = theme_path.read_text(encoding="utf-8")
            font_families.update(FONT_VAR_RE.findall(existing))
            continue
        slug = db.execute("SELECT slug FROM posts WHERE pub = ? LIMIT 1", (pub,)).fetchone()
        if not slug:
            continue
        page = c.get(f"{pub_base(pub)}/p/{slug[0]}", raw=True).text
        m = THEME_PREFIX_RE.search(page)
        if not m:
            print(f"  ! couldn't find theme block for {pub}, skipping", file=sys.stderr)
            continue
        theme_vars = m.group(1)
        font_families.update(FONT_VAR_RE.findall(theme_vars))
        css_links.update(CSS_LINK_RE.findall(page))
        theme_path.write_text(f"{theme_vars}\n", encoding="utf-8")
        print(f"  wrote {theme_path}")

    framework_path = shared / "framework.css"
    if css_links and (refresh or not framework_path.exists()):
        parts = []
        for link in sorted(css_links):
            parts.append(c.get(f"https://substackcdn.com/{link}", raw=True).text)
        framework_path.write_text("\n".join(parts), encoding="utf-8")
        print(f"  wrote {framework_path} ({len(css_links)} stylesheets)")

    fonts_css_path = fonts_dir / "fonts.css"
    if font_families and (refresh or not fonts_css_path.exists()):
        query = "&".join(f"family={f.replace(' ', '+')}:wght@400;600;700" for f in sorted(font_families))
        gf = requests.get(
            f"https://fonts.googleapis.com/css2?{query}&display=swap",
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                                    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"},
            timeout=30,
        ).text
        out_rules = []
        # Each subset is a "/* name */" comment immediately followed by its own @font-face rule.
        for subset, rule in re.findall(r"/\* (\S+) \*/\s*(@font-face\s*\{[^}]*\})", gf):
            if subset != "latin":
                continue
            m = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", rule)
            if not m:
                continue
            font_url = m.group(1)
            fname = hashlib.sha1(font_url.encode()).hexdigest()[:16] + ".woff2"
            dest = fonts_dir / fname
            if not dest.exists():
                dest.write_bytes(requests.get(font_url, timeout=30).content)
            out_rules.append(re.sub(r"url\([^)]+\)", f"url({fname})", rule).strip())
        fonts_css_path.write_text("\n".join(out_rules), encoding="utf-8")
        print(f"  wrote {fonts_css_path} ({len(out_rules)} font files)")


def cmd_theme(args):
    out = Path(args.out)
    db = open_db(out)
    c = Client(load_sid())
    build_shared_style(c, db, out, refresh=args.refresh)


def save_post(db: sqlite3.Connection, c: Client, out: Path, pub: str, post: dict, images: bool) -> str:
    date = (post.get("post_date") or "")[:10]
    authors = ", ".join(b.get("name", "") for b in post.get("publishedBylines") or [])
    html = post.get("body_html") or ""

    pub_dir = out / pub
    base = f"{date}_{safe_name(post['slug'])}"
    if images and html:
        html = download_images(c, html, pub_dir / "images", "images/")

    body_md = html_to_md(html, heading_style="ATX", strip=["script", "style"]).strip()
    body_md = re.sub(r"\n{3,}", "\n\n", body_md)
    access = "preview" if is_preview(post, re.sub(r"\[!\[.*?\]\(.*?\)\]\(.*?\)|!\[.*?\]\(.*?\)|\(http\S*?\)", " ", body_md)) else "full"

    front = {
        "title": post.get("title"),
        "subtitle": post.get("subtitle"),
        "authors": authors,
        "publication": pub,
        "date": post.get("post_date"),
        "url": post.get("canonical_url"),
        "audience": post.get("audience"),
        "access": access,
        "type": post.get("type"),
        "wordcount": post.get("wordcount"),
        "podcast_url": post.get("podcast_url"),
    }
    front_txt = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in front.items() if v not in (None, ""))
    md = f"---\n{front_txt}\n---\n\n# {post.get('title') or ''}\n\n"
    if post.get("subtitle"):
        md += f"*{post['subtitle']}*\n\n"
    md += body_md + "\n"

    wrapped_html = wrap_post_html(
        html, title=post.get("title") or "", subtitle=post.get("subtitle") or "",
        pub=pub, date=date, access=access,
    )

    pub_dir.mkdir(parents=True, exist_ok=True)
    (pub_dir / f"{base}.md").write_text(md, encoding="utf-8")
    (pub_dir / f"{base}.html").write_text(wrapped_html, encoding="utf-8")
    rel = f"{pub}/{base}.md"

    db.execute("DELETE FROM posts_fts WHERE rowid = ?", (post["id"],))
    db.execute(
        """
        INSERT INTO posts (id, pub, slug, title, subtitle, authors, post_date, audience,
                            type, url, wordcount, access, path, fetched_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ON CONFLICT(id) DO UPDATE SET
            pub=excluded.pub, slug=excluded.slug, title=excluded.title, subtitle=excluded.subtitle,
            authors=excluded.authors, post_date=excluded.post_date, audience=excluded.audience,
            type=excluded.type, url=excluded.url, wordcount=excluded.wordcount, access=excluded.access,
            path=excluded.path, fetched_at=excluded.fetched_at
        """,
        (post["id"], pub, post["slug"], post.get("title"), post.get("subtitle"), authors,
         post.get("post_date"), post.get("audience"), post.get("type"), post.get("canonical_url"),
         post.get("wordcount"), access, rel, datetime.now().isoformat(timespec="seconds")),
    )
    db.execute(
        "INSERT INTO posts_fts(rowid, title, subtitle, authors, body, pub) VALUES (?,?,?,?,?,?)",
        (post["id"], post.get("title") or "", post.get("subtitle") or "", authors, body_md, pub),
    )
    db.commit()
    return access


# ---------------------------------------------------------------------------- sync

def iter_archive(c: Client, pub: str):
    url = f"{pub_base(pub)}/api/v1/archive"
    cursor = None
    while True:
        params = {"sort": "new", "limit": PAGE_SIZE}
        if cursor:
            params["cursor"] = cursor
        data = c.get(url, params)
        posts = data.get("posts", []) if isinstance(data, dict) else data
        if not posts:
            return
        yield posts
        cursor = data.get("nextCursor") if isinstance(data, dict) else None
        if not cursor:
            return


def sync_pub(db: sqlite3.Connection, c: Client, out: Path, pub: str, *, full: bool, refresh: bool,
             images: bool, max_posts: int | None) -> tuple[int, int]:
    known = {row[0]: row[1] for row in db.execute("SELECT id, access FROM posts WHERE pub = ?", (pub,))}
    saved = previews = seen = 0
    for page in iter_archive(c, pub):
        page_had_work = False
        for item in page:
            seen += 1
            if max_posts and seen > max_posts:
                return saved, previews
            have = known.get(item["id"])
            if have == "full" and not refresh:
                continue
            # A paid post we only have a preview of: only worth refetching if logged in.
            if have == "preview" and not c.authed and not refresh:
                continue
            page_had_work = True
            try:
                post = c.get(f"{pub_base(pub)}/api/v1/posts/{item['slug']}")
            except requests.HTTPError as e:
                print(f"  ! {item['slug']}: {e}", file=sys.stderr)
                continue
            access = save_post(db, c, out, pub, post, images)
            saved += 1
            previews += access == "preview"
            tag = " (preview only)" if access == "preview" else ""
            print(f"  + {(post.get('post_date') or '')[:10]}  {post.get('title')}{tag}")
        # Incremental mode: once a whole page is already archived, we're caught up.
        if not page_had_work and known and not full:
            break
    return saved, previews


# ------------------------------------------------------------------------ commands

def cmd_subs(args):
    c = Client(load_sid())
    subs = fetch_subscriptions(c)
    for s in subs:
        dom = f"  ({s['custom_domain']})" if s["custom_domain"] else ""
        print(f"{s['subdomain']:<30} {s['membership']:<12} {s['name']}{dom}")
    print(f"\n{len(subs)} subscriptions")
    if args.save:
        Path(args.save).write_text("\n".join(s["subdomain"] for s in subs) + "\n", encoding="utf-8")
        print(f"saved to {args.save}")


def cmd_sync(args):
    out = Path(args.out)
    c = Client(load_sid(), delay=args.delay)
    if not c.authed:
        print("note: no cookie found - paid posts will be saved as previews only.\n")
    if args.pub:
        pubs = [normalize_pub(p, c) for p in args.pub]
    elif args.list:
        lines = Path(args.list).read_text(encoding="utf-8").splitlines()
        pubs = [normalize_pub(l, c) for l in lines if l.strip() and not l.lstrip().startswith("#")]
    else:
        pubs = [s["subdomain"] for s in fetch_subscriptions(c)]
    db = open_db(out)
    total = total_prev = 0
    for i, pub in enumerate(pubs, 1):
        print(f"[{i}/{len(pubs)}] {pub}")
        try:
            n, p = sync_pub(db, c, out, pub, full=args.full, refresh=args.refresh,
                            images=args.images, max_posts=args.max_posts)
        except Exception as e:  # keep going with the next publication
            print(f"  ! failed: {e}", file=sys.stderr)
            continue
        total += n
        total_prev += p
        if not n:
            print("  up to date")
    print(f"\nsaved {total} posts ({total_prev} preview-only) into {out}")


def cmd_search(args):
    db = open_db(Path(args.out))
    sql = """
        SELECT p.pub, substr(p.post_date,1,10), p.title, p.access, p.path,
               snippet(posts_fts, 3, '[', ']', ' ... ', 18)
        FROM posts_fts JOIN posts p ON p.id = posts_fts.rowid
        WHERE posts_fts MATCH ?
    """
    params: list = [args.query]
    if args.pub:
        sql += " AND p.pub = ?"
        params.append(normalize_pub(args.pub))
    if args.category:
        sql += " AND p.category = ?"
        params.append(args.category)
    sql += " ORDER BY bm25(posts_fts, 10.0, 4.0, 2.0, 1.0) LIMIT ?"
    params.append(args.limit)
    try:
        rows = db.execute(sql, params).fetchall()
    except sqlite3.OperationalError as e:
        raise SystemExit(f"bad query: {e}  (tip: wrap phrases in double quotes)")
    for pub, date, title, access, path, snip in rows:
        flag = " [preview]" if access == "preview" else ""
        print(f"{date}  {pub}  {title}{flag}\n    {Path(args.out) / path}\n    {snip.replace(chr(10), ' ')}\n")
    print(f"{len(rows)} result(s)")


def cmd_stats(args):
    db = open_db(Path(args.out))
    rows = db.execute("""
        SELECT pub, count(*), sum(access='preview'),
               sum(category='academic'), sum(category='other'),
               min(substr(post_date,1,10)), max(substr(post_date,1,10))
        FROM posts GROUP BY pub ORDER BY pub
    """).fetchall()
    for pub, n, prev, acad, other, lo, hi in rows:
        tagged = f"{acad or 0:>4} academic  {other or 0:>4} other" if (acad or other) else "untagged"
        print(f"{pub:<30} {n:>5} posts  {prev or 0:>4} preview   {tagged}   {lo} .. {hi}")
    print(f"\n{sum(r[1] for r in rows)} posts across {len(rows)} publications")


BROWSE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Substack Archive</title>
<style>
  :root {
    color-scheme: light dark;
    --bg: #ffffff; --fg: #1a1a1a; --muted: #666; --border: #ddd;
    --card: #f7f7f7; --accent: #2a5db0; --badge-acad: #1f6f43; --badge-other: #8a6d00; --badge-paywalled: #a33a3a;
  }
  @media (prefers-color-scheme: dark) {
    :root { --bg: #15161a; --fg: #e8e8e8; --muted: #9a9a9a; --border: #333;
             --card: #1f2024; --accent: #7aa7ff; --badge-acad: #3fae74; --badge-other: #d1a736; --badge-paywalled: #d16767; }
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--fg); font-family: -apple-system, Segoe UI, Arial, sans-serif; }
  header { padding: 1.25rem 1.5rem 0.75rem; border-bottom: 1px solid var(--border); position: sticky; top: 0; background: var(--bg); z-index: 1; }
  h1 { font-size: 1.2rem; margin: 0 0 0.75rem; }
  .controls { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
  .controls input, .controls select { font-size: 0.9rem; padding: 0.4rem 0.6rem; border: 1px solid var(--border);
    border-radius: 6px; background: var(--card); color: var(--fg); }
  .controls input[type="search"] { flex: 1 1 220px; }
  .summary { font-size: 0.8rem; color: var(--muted); margin-top: 0.5rem; }
  main { padding: 0.5rem 1.5rem 2rem; max-width: 980px; margin: 0 auto; }
  ul { list-style: none; margin: 0; padding: 0; }
  li { border-bottom: 1px solid var(--border); padding: 0.65rem 0; display: flex; flex-direction: column; gap: 0.3rem; }
  .meta { display: flex; flex-wrap: wrap; gap: 0.6rem; align-items: center; min-width: 0; }
  .date { color: var(--muted); font-size: 0.78rem; white-space: nowrap; flex-shrink: 0; }
  .pub { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.03em; color: var(--accent);
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 11rem; flex-shrink: 1; }
  .title-wrap { min-width: 0; }
  a.title { color: var(--fg); text-decoration: none; font-weight: 500; word-break: break-word; }
  a.title:hover { color: var(--accent); text-decoration: underline; }
  .subtitle { color: var(--muted); font-size: 0.85rem; margin-top: 0.1rem; word-break: break-word; }
  .badge { font-size: 0.7rem; padding: 0.1rem 0.5rem; border-radius: 999px; color: #fff; flex-shrink: 0; white-space: nowrap; }
  .badge.academic { background: var(--badge-acad); }
  .badge.other { background: var(--badge-other); }
  .badge.paywalled { background: var(--badge-paywalled); }
  .empty { color: var(--muted); padding: 2rem 0; text-align: center; }
  .controls label { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--fg); white-space: nowrap; }
</style>
</head>
<body>
<header>
  <h1>Substack Archive __TOTAL__ posts</h1>
  <div class="controls">
    <input type="search" id="q" placeholder="Search title or subtitle..." />
    <select id="pub"><option value="">All publications</option>__PUB_OPTIONS__</select>
    <select id="cat">
      <option value="">All categories</option>
      <option value="academic">Academic</option>
      <option value="other">Other</option>
    </select>
    <select id="sort">
      <option value="new">Newest first</option>
      <option value="old">Oldest first</option>
    </select>
    <label><input type="checkbox" id="hidePaywalled" checked /> Hide paywalled</label>
  </div>
  <div class="summary" id="summary"></div>
</header>
<main><ul id="list"></ul></main>
<script>
const POSTS = __POSTS_JSON__;
const list = document.getElementById('list');
const q = document.getElementById('q');
const pubSel = document.getElementById('pub');
const catSel = document.getElementById('cat');
const sortSel = document.getElementById('sort');
const hidePaywalled = document.getElementById('hidePaywalled');
const summary = document.getElementById('summary');

function render() {
  const term = q.value.trim().toLowerCase();
  const pub = pubSel.value, cat = catSel.value, sort = sortSel.value;
  let hiddenPaywalled = 0;
  let rows = POSTS.filter(p => {
    if (p.access === 'preview') {
      if (hidePaywalled.checked) { hiddenPaywalled++; return false; }
    }
    if (pub && p.pub !== pub) return false;
    if (cat && p.category !== cat) return false;
    if (term && !(p.title.toLowerCase().includes(term) || (p.subtitle || '').toLowerCase().includes(term))) return false;
    return true;
  });
  rows.sort((a, b) => sort === 'old' ? a.date.localeCompare(b.date) : b.date.localeCompare(a.date));
  summary.textContent = rows.length + ' of ' + POSTS.length + ' posts'
    + (hiddenPaywalled ? ' (' + hiddenPaywalled + ' paywalled hidden)' : '');
  list.innerHTML = rows.length ? rows.map(p => `
    <li>
      <div class="meta">
        <span class="date">${p.date}</span>
        <span class="pub">${p.pub}</span>
        ${p.category ? `<span class="badge ${p.category}">${p.category}</span>` : ''}
        ${p.access === 'preview' ? '<span class="badge paywalled">paywalled</span>' : ''}
      </div>
      <div class="title-wrap">
        <a class="title" href="${p.html}" target="_blank" rel="noopener">${p.title}</a>
        ${p.subtitle ? `<div class="subtitle">${p.subtitle}</div>` : ''}
      </div>
    </li>`).join('') : '<li class="empty">No posts match.</li>';
}
[q, pubSel, catSel, sortSel, hidePaywalled].forEach(el => el.addEventListener('input', render));
render();
</script>
</body>
</html>
"""


def escape_html(s: str) -> str:
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def cmd_browse(args):
    out = Path(args.out)
    db = open_db(out)
    rows = db.execute("""
        SELECT pub, slug, title, subtitle, substr(post_date,1,10), access, category, path
        FROM posts ORDER BY post_date DESC
    """).fetchall()
    posts = [{
        "pub": pub,
        "title": escape_html(title) or slug,
        "subtitle": escape_html(subtitle),
        "date": date or "",
        "access": access,
        "category": category or "",
        "html": Path(path).with_suffix(".html").as_posix(),
    } for pub, slug, title, subtitle, date, access, category, path in rows]
    pubs = sorted({p["pub"] for p in posts})
    pub_options = "".join(f'<option value="{p}">{p}</option>' for p in pubs)
    html = (BROWSE_TEMPLATE
            .replace("__TOTAL__", str(len(posts)))
            .replace("__PUB_OPTIONS__", pub_options)
            .replace("__POSTS_JSON__", json.dumps(posts, ensure_ascii=False)))
    dest = out / "browse.html"
    dest.write_text(html, encoding="utf-8")
    print(f"wrote {dest}")
    if not args.no_open:
        webbrowser.open(dest.resolve().as_uri())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="archive directory (default: ./archive)")
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("subs", help="list your subscriptions")
    p.add_argument("--save", metavar="FILE", help="also write the subdomains to FILE (for sync --list)")
    p.set_defaults(func=cmd_subs)

    p = sp.add_parser("sync", help="download posts")
    p.add_argument("--pub", nargs="+", help="only these publications (subdomain or URL)")
    p.add_argument("--list", metavar="FILE", help="file of publications, one per line")
    p.add_argument("--full", action="store_true", help="walk the whole archive, not just new posts")
    p.add_argument("--refresh", action="store_true", help="re-download posts already saved")
    p.add_argument("--images", action="store_true", help="download images locally")
    p.add_argument("--max-posts", type=int, help="stop after this many posts per publication")
    p.add_argument("--delay", type=float, default=REQUEST_DELAY, help="seconds between requests")
    p.set_defaults(func=cmd_sync)

    p = sp.add_parser("search", help="full-text search")
    p.add_argument("query", help='FTS5 query, e.g. inflation, "central bank", tariff* AND china')
    p.add_argument("--pub", help="limit to one publication")
    p.add_argument("--category", choices=["academic", "other"], help="limit to a tagged category")
    p.add_argument("--limit", type=int, default=20)
    p.set_defaults(func=cmd_search)

    p = sp.add_parser("stats", help="show what's archived")
    p.set_defaults(func=cmd_stats)

    p = sp.add_parser("browse", help="build a local, offline-friendly index page")
    p.add_argument("--no-open", action="store_true", help="don't open it in the browser automatically")
    p.set_defaults(func=cmd_browse)

    p = sp.add_parser("theme", help="pull each publication's real Substack styling for offline posts")
    p.add_argument("--refresh", action="store_true", help="re-fetch even if already built")
    p.set_defaults(func=cmd_theme)

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
