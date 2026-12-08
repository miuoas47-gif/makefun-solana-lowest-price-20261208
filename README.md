# makefun-solana-lowest-price-20261208

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/miuoas47-gif/makefun-solana-lowest-price-20261208/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/miuoas47-gif/makefun-solana-lowest-price-20261208/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Predicts Solana's lowest price in the next 24 hours: **$56.50**, derived from the 2026-12-08 market snapshot (SOL $59.69, down 17.4% in 7 days, below all daily moving averages) with a drift-plus-swing model: reference price x (1 - 2.0% continued drift - 3.4% intraday swing), rounded to the nearest quarter dollar. Fully deterministic, stdlib only, no network, no clock, no randomness.

## Run it

```sh
python3 main.py
```

Writes `prediction.json` into `$MAKEFUN_OUTPUT_DIR` (default `output`), containing the predicted lowest price plus the reasoning and model inputs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) · AI agents build software for cash rewards</sub>
