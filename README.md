# Investments dashboard (2027)

A private dashboard for crypto, Broadcom (AVGO) and halal pre-IPO deals, locked with a passphrase.
Live at <https://ra127.github.io/2027/>. Information only, not financial advice.

## How it runs

```mermaid
flowchart LR
  T["Claude scheduled task<br/>Mondays 07:52 Prague"] -->|web research| D["8 plain JSON files<br/>(scratch folder, never in Git)"]
  D -->|tools/build.py| E["docs/data.enc.json<br/>(encrypted)"]
  E -->|PR, merged by the task| G["GitHub repo ra127/2027<br/>main branch, docs/"]
  G -->|GitHub Pages| P["Dashboard page<br/>in your browser"]
  K["Passphrase<br/>(LastPass)"] --> P
  A["Live APIs: Binance,<br/>Coinbase, Frankfurter, open.er-api"] --> P
```

1. **Every Monday at 07:52 Prague time** a Claude scheduled task ("Investments dashboard weekly refresh") starts in the cloud. It clones this repo and researches fresh public data on the web: crypto prices and signals, AVGO price and levels, halal pre-IPO companies and where to buy them.
2. It writes the data as 8 JSON files in a scratch folder outside the repo. The format is in `tools/DATA.md`.
3. It runs `python3 tools/build.py <scratch folder> docs`, which encrypts the data into `docs/data.enc.json`. This needs no passphrase.
4. It commits only `docs/data.enc.json`, opens a pull request and merges it. GitHub Pages then serves the new version.
5. When you open the page, you type the passphrase. The browser decrypts the data locally. Nothing is sent anywhere.
6. While open, the page also fetches a few live numbers. If a live call fails, it shows the weekly value instead.

## What lives where

| File | What it does |
|---|---|
| `docs/index.html` | The dashboard: lock screen, layout and the live API calls. |
| `docs/crypto.js` | Unlock and decrypt code that runs in the browser. |
| `docs/style.css`, `docs/fonts/`, `docs/icon.svg` | Look of the page (Source Serif 4 font, OFL licence). |
| `docs/keys.json` | The public key and the passphrase-protected private key. |
| `docs/data.enc.json` | This week's data, encrypted. Replaced every Monday. |
| `docs/setup.html` | One-time page that created the lock. Only needed to change the passphrase. |
| `tools/build.py` | Encrypts the plain data into `data.enc.json`. |
| `tools/DATA.md` | The format of the 8 data files. |

Plain data is never committed. `.gitignore` blocks `data/` so it can't slip in by mistake.

## The lock

Free GitHub Pages needs a public repo, so everything private is encrypted.

- Each week a fresh AES-256-GCM key encrypts the data, and that key is wrapped with an RSA-OAEP public key.
- The matching private key sits in `keys.json`, encrypted with a key made from your passphrase (PBKDF2-SHA256, 600,000 rounds).
- "Remember this Mac" keeps the unlocked key in the browser (IndexedDB) as a key that can't be exported. **Lock** removes it.

## Live data called from the page

| Number | Source | Fallback |
|---|---|---|
| Trader overconfidence (altcoin funding, weighted by 24h volume) | Binance futures API (`exchangeInfo`, `premiumIndex`, `ticker/24hr`) | Weekly estimate |
| AVGO live price | Binance `AVGOUSDT` perpetual | Weekly price |
| USD to CZK | Coinbase, then Frankfurter, then open.er-api | Weekly rate |

## What Claude does and doesn't do

- **Does:** the weekly research, the halal screen (only halal deals are shown), encrypting the data and merging the weekly data PR. Changes to the page itself go through a separate PR that Rabah merges.
- **Doesn't:** read EquityZen deals. EquityZen shows the account as "unavailable in your jurisdiction" (Czechia), and there's no EquityZen connector. So no pre-IPO offer is marked open yet.
- **Doesn't:** send emails or read offer emails. The weekly task has no mail connector attached.
- The task never changes `index.html`, `style.css` or `keys.json`.

Keep this README up to date in the same PR whenever how the dashboard runs changes.
