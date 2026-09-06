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

Stats are namespaced per level **and** drill mode (`localStorage` key
`atm-by-hand-v3`, migrates v2 → quiz). Pure static site, no build step.
Installable as an offline PWA.

## Files

| file | purpose |
|---|---|
| `index.html` | the whole app (engine, UI, styles) |
| `manifest.webmanifest` | PWA metadata |
| `sw.js` | service worker — caches everything for offline use |
| `icon-192.png` / `icon-512.png` / `apple-touch-icon.png` | app icons |

## Run locally

Service workers need HTTP, not `file://`. Any static server works, e.g.
`npx serve` or VS Code Live Server. Opening `index.html` directly still runs
the app (just without offline caching).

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
