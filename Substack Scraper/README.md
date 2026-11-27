# Substack archive

Downloads every post from the Substacks you subscribe to as Markdown (plus the raw HTML), and builds a SQLite full-text index you can search.

## Setup (one time)

Python 3.12 is installed at `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`, with `requests` and `markdownify`. The examples below assume you've set this alias in PowerShell:

```powershell
Set-Alias py3 "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
```

### Login cookie (for your subscription list and paid posts)

1. Sign in at substack.com in your browser.
2. Open DevTools (F12), go to **Application** (Chrome/Edge) or **Storage** (Firefox), then **Cookies** → `https://substack.com`.
3. Copy the **value** of the `substack.sid` cookie.
4. Paste it into a file named `cookie.txt` next to `substack_archive.py`. You can also set the `SUBSTACK_SID` environment variable instead.

Treat this cookie like a password: anyone who has it is logged in as you. The cookie expires after a while. When the `subs` command starts saying "Please sign in", get a fresh one.

Without a cookie you can still archive free posts with `--pub`. Paid posts are then saved as previews only, and they're downloaded again in full once you add a cookie.

## Usage

```powershell
py3 substack_archive.py subs                         # list your subscriptions
py3 substack_archive.py sync                         # archive all of them (first run walks the whole back catalog)
py3 substack_archive.py sync --pub noahpinion www.astralcodexten.com
py3 substack_archive.py sync --images                # also save images locally
py3 substack_archive.py search "central bank"
py3 substack_archive.py search "tariff* AND china" --pub noahpinion
py3 substack_archive.py stats
```

Other `sync` options:

- `--list FILE`: read publications from a file, one per line. `subs --save subs.txt` writes one for you to edit.
- `--full`: walk the entire archive again instead of stopping once it reaches posts it already has.
- `--refresh`: download posts again even if they're already saved.
- `--max-posts N`: stop after N posts per publication.
- `--delay SECONDS`: the wait between requests. The default is 1s; raise it if you get rate-limited.

After the first run, `sync` is incremental. Run it whenever you like, or on a schedule.

Search uses [SQLite FTS5 syntax](https://www.sqlite.org/fts5.html#full_text_query_syntax): `"exact phrase"`, `prefix*`, `AND` / `OR` / `NOT`, and `NEAR(a b, 10)`. Results are ranked with title matches first.

## Output

```
archive/
  index.db                       SQLite: `posts` table (metadata) + `posts_fts` (full text)
  <publication>/
    2026-11-25_post-slug.md      Markdown with front matter (title, author, date, url, access…)
    2026-11-25_post-slug.html    raw post HTML
    images/                      only with --images
```

`access` is `full` or `preview`. A post is marked `preview` when it's paywalled and the text that came back is much shorter than its stated word count.

You can also query `index.db` with any SQLite tool, for example:
`SELECT pub, title FROM posts WHERE post_date > '2026-01-01'`.

## Notes

- This uses Substack's unofficial internal API, so it can change. It worked on 2026-11-27.
- It only downloads content your account can already read, at a polite rate. Keep the archive for your own use.
