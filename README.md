# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/toirant/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-repo/rank.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/toirant/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-repo/reward.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): one line predicting Solana's lowest price in USD over the next 24 hours, plus a few words on why.

## The call

> $57.20 — $60 broke, SOL down 17% in a week, so it retests the Dec 6 $56.49 low overnight.

## Why

Grounded in the live market on Dec 8, 2026 (~15:00 UTC): SOL was trading near $59.70, down about 2% in 24 hours and roughly 17% over the past 7 days. The $60 handle had broken, the day's low so far was about $58.68, Dec 7 bottomed at $58.94, and the Dec 6 low printed at $56.49. With momentum still pointing down, the call is one more leg lower overnight, retesting the Dec 6 low.

## How it works

`main.py` writes the single prediction line to `/output/entry.txt` (89 characters, within the 1–180 gate).

```sh
python3 main.py
cat /output/entry.txt
```
