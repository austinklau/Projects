# ATM by Hand

A single-page tool for practicing at-the-money option pricing by hand:
premium, vega, dollar gamma, and daily theta. Black–Scholes ground truth,
r = q = 0, 252-day year. Three tabs — Explore, Drill, Reference.

Pure static site, no build step. Installable as an offline PWA.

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

## Deploy to GitHub Pages

1. Create a repo (e.g. `atm-by-hand`) and push the contents of this folder to
   its root on `main`.
2. Repo → **Settings → Pages** → Source: *Deploy from a branch*, branch
   `main`, folder `/ (root)`. Save.
3. Wait ~1 min. Site is live at
   `https://<user>.github.io/atm-by-hand/`.

Update the app: bump `CACHE` in `sw.js` (e.g. `-v5`) so installed clients pull
the new version, commit, push.

## Install on iPhone

Open the Pages URL in Safari → Share → **Add to Home Screen**. Launches
standalone; works with no connection after the first load. Drill stats are
stored per-origin in the browser, so they persist across launches but do not
sync between devices.
