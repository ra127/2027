# 2027: investments dashboard

A private dashboard at https://ra127.github.io/2027/, locked with a passphrase. It has four parts: crypto (sell or wait), Broadcom (weekly levels plus a personal tracker), Broadcom analyst price targets, and halal pre-IPO deals. Information only, not financial advice.

## How it runs

```
 Every Monday 07:52 Prague                      Your browser (on open / Refresh now)
 ┌──────────────────────────────┐               ┌───────────────────────────────────────┐
 │ Claude scheduled task        │               │ docs/index.html                       │
 │ (fresh cloud session)        │               │  1. passphrase -> unlock private key  │
 │  web research: prices, F&G,  │               │     (docs/keys.json, PBKDF2 + AES)    │
 │  AVGO levels, analyst targets│               │  2. decrypt data.enc.json (weekly)    │
 │  halal deals; JSON files temp│               │     and personal.enc.json (tracker)   │
 │  tools/build.py -> encrypt   │               │  3. live fetches:                     │
 │  PR + squash merge to main   │──push──┐      │     Binance: AVGO price + daily       │
 └──────────────────────────────┘        │      │     candles -> live levels; funding   │
                                         │      │     Coinbase/Frankfurter/er-api: CZK  │
                                         ▼      └───────────────────────────────────────┘
                              GitHub repo ra127/2027 (public)                ▲
                              docs/ served by GitHub Pages ──────────────────┘
```

- **Hosting:** GitHub Pages serves `docs/` from `main`. The repo is public, so everything personal is encrypted.
- **Weekly refresh:** a Claude scheduled task runs every Monday at 07:52 Prague time. It researches fresh data, writes the plain JSON outside the repo, runs `tools/build.py` to make `docs/data.enc.json`, and merges a PR. It needs no secret and never edits the page code or `personal.enc.json`.
- **Live data in the page:** the AVGO price (Binance AVGOUSDT perpetual), fresh AVGO support and resistance levels worked out in the browser from Binance daily candles (pivot points, 20/50/100/200-day averages, 20 and 60-day highs and lows; they replace the weekly levels on every open and Refresh now), altcoin funding across all Binance altcoin perpetuals, and the USD to CZK rate. If a live source fails, the weekly snapshot is shown.

## Files

- `docs/index.html`, `docs/style.css`, `docs/crypto.js`: the page and its decryption code.
- `docs/keys.json`: public key, plus the private key encrypted with your passphrase. Never change it.
- `docs/data.enc.json`: the week's market data, encrypted. Format in `tools/DATA.md`. From the weekly run on, it also carries the per-analyst price targets (`avgo_analysts`).
- `docs/analysts.enc.json`: the first analyst list (11 Dec 2026), used until the weekly data includes `avgo_analysts`.
- `docs/personal.enc.json`: your average price, goal price, sell target and buy date, encrypted. The page turns these into percentages only.
- `tools/build.py`: encrypts the weekly data. Usage: `python3 tools/build.py <data_dir> docs`.
- `tools/seal.py`: encrypts a standalone file. Usage: `python3 tools/seal.py <file.json> docs [name]` (name defaults to `personal`). Run it only when the personal settings change.
- `docs/setup.html`: one-time page that created the lock.

## The lock

Each file gets a fresh AES-256-GCM key, wrapped with an RSA-OAEP-3072 public key. The private key sits in `keys.json`, encrypted with a key derived from your passphrase (PBKDF2-SHA256, 600,000 rounds). A trusted Mac keeps the unlocked key in the browser as a non-extractable key. **Lock** removes it.

## Broadcom tracker

Four rows, all from the live price: time held toward the 3-year Czech tax-free mark, gain or loss against your average price (centred at 0%), how far the price still has to rise to your sell target, and a 0 to 150 "% of goal" gauge with 100 as the goal. No money amounts appear anywhere on the page.
