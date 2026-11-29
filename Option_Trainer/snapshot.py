#!/usr/bin/env python3
"""
snapshot.py - pull real ETF option chains into market.js for the
"Real ETFs" source in Options by Hand.

    python3 -m pip install yfinance       # one time
    python3 snapshot.py                   # every ticker in tickers.txt
    python3 snapshot.py --only SPY TLT    # refresh a few, keep the rest

For each ticker it stores the spot, about eight expiries from roughly
1 week to 1 year out, and for each expiry the ATM-forward implied vol plus
the out-of-the-money strikes with their own implied vols (puts below the
forward, calls above).

IVs are the ones a desk would quote: Black-76 on the forward implied by
put-call parity, discounted at the 13-week T-bill rate, with time in trading
days / 252. The app then prices at that IV with r = q = 0 and F = spot, so its
premium ignores carry and dividends by design; only the vol is "real".
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import sys
import time

try:
    import numpy as np
    import yfinance as yf
except ImportError:
    sys.exit("snapshot.py needs yfinance:  python3 -m pip install yfinance")

HERE = os.path.dirname(os.path.abspath(__file__))
DPY = 252
TENORS = [5, 10, 21, 42, 63, 126, 189, 252]   # target trading days to expiry
MAX_X = 2.0          # keep strikes within this many sigmas of spot
MAX_STRIKES = 24     # per expiry, after the sigma filter
MAX_SPREAD = 0.40    # drop quotes whose (ask - bid) / mid is wider than this

# NYSE full-day closures. Used to count trading days to expiry.
NYSE_HOLIDAYS = [
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25",
    "2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31",
    "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24",
    "2028-01-17", "2028-02-21", "2028-04-14", "2028-05-29", "2028-06-19",
    "2028-07-04", "2028-09-04", "2028-11-23", "2028-12-25",
]


def trading_days(asof: dt.date, expiry: dt.date) -> int:
    """Trading days after `asof` up to and including `expiry` (asof = a close)."""
    one = dt.timedelta(days=1)
    return int(np.busday_count(asof + one, expiry + one, holidays=NYSE_HOLIDAYS))


# ---------- Black-Scholes, r = q = 0 ----------
def ncdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def bs_price(S: float, K: float, v: float, call: bool) -> float:
    """v = total vol sigma * sqrt(T)."""
    if v <= 0:
        return max(0.0, S - K) if call else max(0.0, K - S)
    d1 = math.log(S / K) / v + 0.5 * v
    c = S * ncdf(d1) - K * ncdf(d1 - v)
    return c if call else c - (S - K)


def implied_vol(price: float, S: float, K: float, T: float, call: bool):
    intrinsic = max(0.0, S - K) if call else max(0.0, K - S)
    if not (price > intrinsic + 1e-6):
        return None
    lo, hi = 1e-4, 4.0 * math.sqrt(T) + 1.0
    if bs_price(S, K, hi, call) < price:
        return None
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if bs_price(S, K, mid, call) < price:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi) / math.sqrt(T)


# ---------- helpers ----------
def read_tickers(path: str):
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            out.append((parts[0].upper(), parts[1].strip() if len(parts) > 1 else ""))
    return out


def pick_expiries(asof: dt.date, listed):
    """For each target tenor, the listed expiry closest in log-time; deduped."""
    dated = []
    for s in listed:
        e = dt.date.fromisoformat(s)
        d = trading_days(asof, e)
        if d >= 3:
            dated.append((e, d))
    chosen = {}
    for target in TENORS:
        if not dated:
            break
        e, d = min(dated, key=lambda ed: abs(math.log(ed[1] / target)))
        if abs(math.log(d / target)) <= math.log(1.6):
            chosen[e] = d
    return sorted(chosen.items())


def fair_price(r, asof: dt.date):
    """Bid/ask mid when the market is two-sided and tight enough. Otherwise the
    last trade, if it printed in the snapshot session and inside the quote.
    (Thin ETF chains often show bid 0 / ask 4.90 after the close.)"""
    bid, ask = float(r.bid or 0), float(r.ask or 0)
    if bid > 0 and ask > bid:
        mid = 0.5 * (bid + ask)
        if (ask - bid) / mid <= MAX_SPREAD:
            return mid
    last = float(r.lastPrice or 0)
    when = getattr(r, "lastTradeDate", None)
    try:
        traded = when is not None and when.tz_convert("America/New_York").date() == asof
    except Exception:
        traded = False
    if traded and last > 0 and last >= bid and (ask <= 0 or last <= ask):
        return last
    return None


def risk_free_rate() -> float:
    """13-week T-bill yield (^IRX), as a decimal. Falls back to 4%."""
    try:
        h = yf.Ticker("^IRX").history(period="5d")
        r = float(h["Close"].iloc[-1]) / 100
        if 0 <= r < 0.2:
            return r
    except Exception:
        pass
    return 0.04


def two_sided(df):
    out = {}
    for r in df.itertuples(index=False):
        bid, ask = float(r.bid or 0), float(r.ask or 0)
        if bid > 0 and ask > bid and (ask - bid) / (0.5 * (bid + ask)) <= MAX_SPREAD:
            out[float(r.strike)] = 0.5 * (bid + ask)
    return out


def implied_forward(chain, S: float, T: float, DF: float) -> float:
    """Median of K + (C - P) / DF over near-the-money strikes quoted both sides."""
    c, p = two_sided(chain.calls), two_sided(chain.puts)
    ests = [K + (c[K] - p[K]) / DF for K in c if K in p and abs(math.log(K / S)) < 0.06]
    if ests:
        F = float(np.median(ests))
        if abs(math.log(F / S)) < 0.15:
            return F
    return S / DF


def otm_quotes(df, F: float, T: float, DF: float, call: bool, asof: dt.date):
    rows = []
    for r in df.itertuples(index=False):
        K = float(r.strike)
        if (call and K < F) or (not call and K > F):
            continue
        price = fair_price(r, asof)
        if price is None:
            continue
        iv = implied_vol(price / DF, F, K, T, call)   # Black-76: undiscounted price on F
        if iv is None or not (0.02 <= iv <= 3.0):
            continue
        rows.append((K, iv))
    return rows


def atm_vol(puts, calls, S: float):
    """Linear interpolation in strike between the put just below and call just above.
    Only strikes within 10% of the forward count; otherwise there's no ATM quote."""
    near = lambda r: abs(math.log(r[0] / S)) <= 0.10
    below = max(puts, key=lambda p: p[0]) if puts else None
    above = min(calls, key=lambda c: c[0]) if calls else None
    below = below if below and near(below) else None
    above = above if above and near(above) else None
    if below and above and above[0] > below[0]:
        w = (S - below[0]) / (above[0] - below[0])
        return below[1] + w * (above[1] - below[1])
    side = below or above
    if side and abs(math.log(side[0] / S)) < 0.03:
        return side[1]
    return None


def despike(rows, tol: float = 0.25):
    """A smile is smooth: drop any strike whose IV is more than `tol` off the
    median of its two neighbours on each side (stale prints, one-sided quotes)."""
    rows = sorted(rows)
    keep = []
    for i, (K, iv) in enumerate(rows):
        nb = [r[1] for r in rows[max(0, i - 2):i] + rows[i + 1:i + 3]]
        if len(nb) >= 2:
            med = float(np.median(nb))
            if abs(iv / med - 1) > tol:
                continue
        keep.append((K, iv))
    return keep


def thin(rows, n: int):
    if len(rows) <= n:
        return rows
    idx = sorted({round(i * (len(rows) - 1) / (n - 1)) for i in range(n)})
    return [rows[i] for i in idx]


def snap_ticker(tk: str, label: str, rate: float):
    t = yf.Ticker(tk)
    hist = t.history(period="5d", auto_adjust=False)
    if hist.empty:
        raise RuntimeError("no price history")
    S = float(hist["Close"].iloc[-1])
    asof = hist.index[-1].date()
    exps = []
    for e, d in pick_expiries(asof, t.options):
        T = d / DPY
        DF = math.exp(-rate * (e - asof).days / 365)   # discounting runs on calendar days
        chain = t.option_chain(e.isoformat())
        F = implied_forward(chain, S, T, DF)
        puts = otm_quotes(chain.puts, F, T, DF, call=False, asof=asof)
        calls = otm_quotes(chain.calls, F, T, DF, call=True, asof=asof)
        clean = despike(puts + calls)
        puts = [r for r in clean if r[0] <= F]
        calls = [r for r in clean if r[0] >= F]
        atm = atm_vol(puts, calls, F)
        if atm is None:
            continue
        rows = [r for r in sorted(puts + calls)
                if abs(math.log(r[0] / F)) / (r[1] * math.sqrt(T)) <= MAX_X
                and 0.5 * atm <= r[1] <= 2.5 * atm]          # drop stale / one-sided outliers
        rows = thin(rows, MAX_STRIKES)
        if not rows:
            continue
        exps.append({
            "date": e.isoformat(),
            "d": d,
            "fwd": round(F, 2),
            "atm": round(atm, 4),
            "k": [[round(K, 2), round(iv, 4)] for K, iv in rows],
        })
        time.sleep(0.2)   # be polite to the endpoint
    if not exps:
        raise RuntimeError("no usable expiries")
    return {"tk": tk, "name": label, "asof": asof.isoformat(), "spot": round(S, 2), "exps": exps}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tickers", default=os.path.join(HERE, "tickers.txt"))
    ap.add_argument("--out", default=os.path.join(HERE, "market.js"))
    ap.add_argument("--only", nargs="+", metavar="TK", help="refresh just these; keep the rest of market.js")
    ap.add_argument("--scheduled", action="store_true",
                    help="for the after-close GitHub Action: do nothing unless today (New York) was a "
                         "trading session and market.js doesn't already hold today's close")
    args = ap.parse_args()

    wanted = read_tickers(args.tickers)
    order = [tk for tk, _ in wanted]
    previous, previous_asof = {}, None
    if os.path.exists(args.out):
        try:
            with open(args.out, encoding="utf-8") as fh:
                text = fh.read()
            data = json.loads(text[text.index("{"):text.rindex("}") + 1])
            previous = {x["tk"]: x for x in data.get("tickers", [])}
            previous_asof = data.get("asof")
        except (ValueError, KeyError):
            previous = {}

    if args.scheduled:
        from zoneinfo import ZoneInfo
        today = dt.datetime.now(ZoneInfo("America/New_York")).date()
        last_bar = yf.Ticker("SPY").history(period="5d").index[-1].date()
        if last_bar != today:
            print("no session today (%s; last SPY bar %s) - nothing to do" % (today, last_bar))
            return
        if previous_asof == today.isoformat():
            print("market.js already holds the %s close - nothing to do" % today)
            return

    only = {x.upper() for x in args.only} if args.only else None
    rate = risk_free_rate()
    print("discount rate %.2f%% (13-week T-bill)" % (rate * 100))
    result = {}
    for tk, label in wanted:
        if only is not None and tk not in only:
            if tk in previous:
                result[tk] = previous[tk]
            continue
        try:
            snap = snap_ticker(tk, label, rate)
            result[tk] = snap
            atms = ", ".join("%dd %.1f%%" % (e["d"], e["atm"] * 100) for e in snap["exps"][:3])
            print("%-5s spot %9.2f  %d expiries  ATM %s ..." % (tk, snap["spot"], len(snap["exps"]), atms))
        except Exception as exc:  # keep going; one bad ticker shouldn't sink the file
            print(f"{tk:5s} skipped: {exc}", file=sys.stderr)
            if tk in previous:
                result[tk] = previous[tk]
                print(f"{tk:5s} kept the previous snapshot from {previous[tk].get('asof')}", file=sys.stderr)

    tickers = [result[tk] for tk in order if tk in result]
    if not tickers:
        sys.exit("nothing to write")
    out = {
        "generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "asof": max(t["asof"] for t in tickers),
        "convention": "Black-76 IV on the parity-implied forward, from bid/ask mid; trading days / 252",
        "rate": round(rate, 4),
        "tickers": tickers,
    }
    # A script (not .json) so the app can load it with <script src>, which works
    # when index.html is opened straight from disk (file://), where fetch() doesn't.
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("/* Real-ETF option snapshot for Options by Hand. Written by snapshot.py - don't edit by hand. */\n")
        fh.write('window.MARKET_DATA = {"generated":%s,"asof":%s,"convention":%s,"rate":%s,"tickers":[\n' % (
            json.dumps(out["generated"]), json.dumps(out["asof"]), json.dumps(out["convention"]),
            json.dumps(out["rate"])))
        fh.write(",\n".join(json.dumps(t, separators=(",", ":")) for t in tickers))
        fh.write("\n]};\n")
    print(f"wrote {args.out}: {len(tickers)} tickers, as of {out['asof']}")


if __name__ == "__main__":
    main()
