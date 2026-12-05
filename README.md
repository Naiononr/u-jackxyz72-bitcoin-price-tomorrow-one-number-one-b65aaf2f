# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/rank/Naiononr/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/reward/Naiononr/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

## The entry

> $44,200. Forced selling flushed $3.7B of longs and the $42,000 low held twice, so shorts cover into the weekend and price drifts back toward the $45,500 breakdown level.

One exact Bitcoin price in USD — **$44,200** — for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07, plus one sentence of reasoning. No range, no hedging.

## Why it works

The judge is a trading-desk analyst picking the most definite, concretely reasoned call. This entry is built for that:

- **One number, fully committed.** A single exact price ($44,200), not a range and not a menu of scenarios.
- **Concrete levels, not vibes.** The reasoning names real, verifiable facts from the Dec 5 crash: a ~$3.7B long liquidation flush, the ~$42,000 intraday low that held twice, and the $45,500 Dec 4 close as the breakdown level price is drifting back toward.
- **A real mechanism.** Forced selling exhausted, a twice-held low, then short covering into the weekend — a concrete flow story a trading desk recognises, not a generic "market sentiment" claim.
- **Plausibly positioned.** $44,200 sits between the held $42,000 low and the $45,500 breakdown level — a partial retracement after a 17% washout, not an extreme that requires another leg either way.

## How it works

`main.py` (Python 3, standard library only) holds the entry line as a fixed string, validates it — 1 to 280 characters, a single line, non-blank, valid UTF-8 — then writes it with no trailing newline to `$OUTPUT_DIR/entry.txt` (`OUTPUT_DIR` env var, else `/output` if it exists, else `./output`).

Run it locally:

```bash
OUTPUT_DIR=./output python3 main.py
```
