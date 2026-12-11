# Dashboard data format

`tools/build.py <data_dir> docs` reads these files from a folder that is never committed and writes `docs/data.enc.json`. Each file below shows one example row with every field the page reads. Keep the field names; replace the values.

## meta.json

```json
{
 "updated": "2026-12-04",
 "summary": "Crypto is in extreme fear with no exit signal on. Broadcom sits between support near $330 and its pivot near $341 ahead of earnings on December 9.",
 "signals_note": "Interim signals until the three sell signals from your YouTube Short are extracted.",
 "sources": "CoinGlass, Cryptoticker, MetaMask (crypto); Blockchain.news, Tradingpedia, AgentMarts (Broadcom); EquityZen blog and help centre, Pilar platform comparison, AI Business (pre-IPO)"
}
```

## crypto_assets.json (a list of rows)

```json
{
 "asset": "DOGE",
 "price": 0.0563,
 "chg_24h": -2.43,
 "chg_30d": -25.2,
 "chg_1y": -62.94,
 "ath": 0.7376,
 "ath_date": "2021-05-08",
 "pct_below_ath": -92.4,
 "funding_rate_pct": 0.0096,
 "as_of": "2026-12-03",
 "source": "CoinGlass"
}
```

## crypto_signals.json (a list of rows)

```json
{
 "id": "fng",
 "signal": "Market mood",
 "metric": "Crypto Fear & Greed index (0 to 100)",
 "value": 13,
 "display": "13, extreme fear",
 "sell_when": "Above 75 (extreme greed)",
 "buy_when": "Below 25 (extreme fear)",
 "state": "buy",
 "pos": 0.13,
 "source": "Alternative.me via Cryptoticker, Dec 3"
}
```

## avgo_levels.json (a list of rows)

```json
{
 "level": "200-day average, options gamma flip",
 "price": 369.6,
 "kind": "resistance",
 "note": "Main trend line. Above it, the downtrend since spring is broken."
}
```

## avgo_stats.json (a list of rows)

```json
{
 "close": 343.07,
 "close_date": "2026-12-03",
 "premarket": 330.85,
 "premarket_chg": -3.5,
 "rsi14": 54,
 "sma50": 327.7,
 "sma200": 369.6,
 "atr14": 14.1,
 "earnings_date": "2026-12-09",
 "target_avg": 518,
 "usd_czk": 21.80,
 "target_n": 50
}
```

## avgo_watch.json (a list of rows)

```json
{
 "when": "Dec 9",
 "item": "Q4 earnings",
 "detail": "The big mover. Watch AI semiconductor revenue and next-quarter guidance, especially custom chip (XPU) demand from Google and other hyperscalers. A typical earnings move is about 1.5 times the daily range of $14."
}
```

## preipo.json (a list of rows)

```json
{
 "company": "Databricks",
 "sector": "AI and data platform",
 "valuation": "Over $100B (Series K, Sep 2025)",
 "ipo": "Widely expected; filing timing not confirmed",
 "popularity": 97,
 "view": "Worth a look",
 "why": "Largest AI infrastructure name with real revenue ($2.6B FY Jan 2025). Secondaries traded near the last round. Also held by Robinhood Ventures Fund (RVI)."
}
```

## platforms.json (a list of rows)

```json
{
 "platform": "EquityZen",
 "owner": "Morgan Stanley (since Jan 2026)",
 "minimum": "$10,000 (some deals $5,000)",
 "buyer_fee": "2.5% one time",
 "czech": "Yes. Non-US investors accepted if accredited by the SEC definition; Czechia is not restricted.",
 "notes": "Mostly single-company funds. Closes take 8 to 11 weeks. US tax forms only (W-8)."
}
```

Notes:
- `crypto_signals.state` is `buy`, `sell` or `neutral`; `pos` is 0 (buy end) to 1 (exit end) on the gauge.
- `avgo_levels.kind` is `support`, `resistance` or `pivot`.
- `preipo.halal` is `pass` or `fail` (Shariah screen: no interest-based lending or finance, alcohol, gambling, pork, adult, weapons, tobacco; fail on known heavy debt above about 33% of value). `preipo.halal_note` says why in one short sentence. Only `pass` rows are shown; `fail` rows are listed as left out. Never mark a company `Worth a look` unless it passes.
- `preipo.where_to_buy` is the platform where Rabah (Czech resident, accredited) can buy now, e.g. `EquityZen`; `preipo.buy_status` is `live` only when an open buy offer is confirmed, else `unconfirmed`; `preipo.buy_note` explains (and must say how to buy when the platform is not EquityZen). Only `live` rows appear in the main table.
- `preipo.view` is `Worth a look`, `Watch` or `Pass for now`.

`avgo_stats.usd_czk`: USD to CZK market rate (koruna per $1) taken at the same time as the latest AVGO quote. The page shows it until a live rate loads, and as the fallback if no live source answers.

## avgo_analysts.json (optional, picked up by build.py)

Per-analyst Broadcom price targets, shown in the Analysts tab. Include each firm's latest target, newest first is not required (the page sorts by target).

```json
{"as_of": "2026-12-11",
 "consensus": "One sentence: average target, number of analysts, rating split, with sources.",
 "rows": [{"firm": "Robert W. Baird", "analyst": "Tristan Gerra", "rating": "Outperform", "target": 690, "prev": 630, "date": "2026-12-10"}],
 "sources": "Benzinga, MarketBeat, StockAnalysis"}
```
`prev` is the firm's previous target or null; `analyst` may be "".
