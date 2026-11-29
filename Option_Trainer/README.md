# Options by Hand

A single-page tool for practicing option pricing by hand, checked against
Black–Scholes (r = q = 0, 252-day year). Three tabs — Explore, Drill,
Reference — and two levels:

- **L1 · ATM** — premium, vega, dollar gamma, daily theta for the
  at-the-money option. The 0.4·S·σ√T family.
- **L2 · Moneyness** — OTM/ITM strikes via the Hardy decomposition
  (`price = intrinsic + ATM price × HardyFactor`, HF from `|x|` sigmas to
  the strike), plus delta and the greek decay `g = e^(−½x²)`. Trains the
  mental method from *fermatslastspreadsheet.com/2012/04/05/pricing-options-in-your-head*.

Each level's Drill runs in two modes, toggled in the drill panel:

- **Quiz** — type an estimate for each parameter; graded within tolerance,
  with a signed-bias readout (runs rich / cheap).
- **Flashcard** — pick the right value from 5 options per parameter. Each set
  is correct + one decade-off + one factor-of-~3-off + two near-misses, every
  distractor jittered off the true value so the options never share a clean
  mantissa (no backing out the answer as "925 × 10ᵏ"); sign / complement traps
  where they apply.

And it draws problems from one of two sources, also toggled in the drill panel:

- **Random** — spot, days and vol picked from fixed grids (the original drill).
- **Real ETFs** — a real ticker's spot, a real listed expiry and its real
  implied vol, from the snapshot in `market.js`. L1 uses the ATM-forward
  IV with K = spot. L2 picks a real listed OTM strike at *its own* IV, so the
  skew shows up, and the reveal prints the ATM vol against the strike's vol.
  Grading is still Black–Scholes at that IV with r = q = 0: the vol is
  real, while carry and dividends are left out on purpose. A ticker picker
  under the toggles switches names on and off (saved per browser).

Stats are namespaced per level, drill mode **and** source (`localStorage` key
`atm-by-hand-v3`, slots like `2.quiz.real`; migrates v2 → quiz). Source and
ticker choices live under `obh-prefs-v1`. Pure static site, no build step.
Installable as an offline PWA.

## Real ETF data

`snapshot.py` reads `tickers.txt` and writes `market.js`:

```
python3 -m pip install yfinance     # one time
python3 snapshot.py                 # all tickers in tickers.txt
python3 snapshot.py --only SPY TLT  # refresh some, keep the rest
```

To add or drop a name, edit `tickers.txt` (ticker, then an optional label)
and re-run. The app shows whatever tickers `market.js` holds, so no code
changes are needed.

For each ticker it keeps about eight expiries targeting 5, 10, 21, 42, 63, 126,
189 and 252 trading days. Each expiry gets the ATM-forward IV and up to 24
OTM strikes within 2σ. IVs are Black-76 on the forward implied by put-call
parity, discounted at the 13-week T-bill (`^IRX`). Prices are bid/ask mids;
when the market is one-sided, the last trade is used, but only if it printed
in the snapshot session. IVs that jump off their neighbours on the smile are
dropped.

A GitHub Action (`.github/workflows/refresh-etf-snapshot.yml` at the repo
root) does this automatically: it runs `snapshot.py --scheduled` at 4:17pm New
York time each weekday and commits `market.js` to `main`, which redeploys
Pages. `--scheduled` skips market holidays and days already snapshotted. To
refresh by hand from GitHub, use Actions → *Refresh ETF option snapshot* →
*Run workflow*.

If you run it yourself, do it during market hours, or soon after the close, on a trading day. After
the close and on weekends, thin chains (LQD, HYG, XLRE, IEI) lose their quotes,
and those tickers come back with fewer expiries and noisier vols. Commit
`market.js` along with the rest; the service worker fetches it network-first,
so a new snapshot shows up on the next open.

## Files

| file | purpose |
|---|---|
| `index.html` | the whole app (engine, UI, styles) |
| `market.js` | real ETF snapshot (spot, expiries, strike IVs), written by `snapshot.py` |
| `snapshot.py` | pulls option chains via yfinance into `market.js` |
| `tickers.txt` | which ETFs `snapshot.py` pulls, one per line |
| `manifest.webmanifest` | PWA metadata |
| `sw.js` | service worker — caches everything for offline use |
| `icon-192.png` / `icon-512.png` / `apple-touch-icon.png` | app icons |

## Run locally

Just open `index.html` — both Random and Real ETFs work from `file://`
(`market.js` loads as a plain script, not via `fetch`). Only the offline
service worker needs HTTP; any static server works for that, e.g.
`python3 -m http.server`, `npx serve` or VS Code Live Server.

## Deploy (GitHub Pages)

This folder lives inside the `austinklau/Projects` repo. Pages is enabled on
that repo (deploy from `main`, root), and because every path in the app is
**relative** (`./`, `sw.js`, `icon-192.png`), the subfolder just becomes part
of the URL. No per-folder config, no Actions workflow.

Live at: **https://austinklau.github.io/Projects/Option_Trainer/**

To ship a change: edit files here, bump `CACHE` in `sw.js` (`-v6`, `-v7`, …)
so installed clients refresh, then `git add`, `commit`, `push`. Pages
redeploys in ~1 minute.

Never put an `index.html` at the repo root unless you want it to become the
Pages home page — the app does not depend on it.

## Install on iPhone

Open the URL above in Safari → Share → **Add to Home Screen**. Launches
standalone; works with no connection after the first load. Drill stats are
stored per-origin in the browser (`https://austinklau.github.io`), so they
persist across launches but do not sync between devices.
