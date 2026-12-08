#!/usr/bin/env python3
"""Predict Solana's lowest price (USD) over the next 24 hours.

make.fun bounty: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
("Prediction: Solana's Lowest Price in the Next 24 Hours").

The prediction is a fixed, reasoned value baked into this program: it is
computed deterministically from the market snapshot recorded below, taken
2026-12-08 ~16:26 UTC. No arguments, no clock, no randomness, no network,
no files outside this program. Run with:

    python3 main.py

It writes prediction.json into $MAKEFUN_OUTPUT_DIR (default "output") and
exits 0. Two runs produce byte-identical output.
"""

import json
import os

# ---------------------------------------------------------------------------
# Market snapshot (Binance SOL/USDT and cross-venue aggregates, 2026-12-08)
# ---------------------------------------------------------------------------
# Reference price at snapshot time: USD 59.69 (venues ranged 59.69-60.45).
REFERENCE_PRICE_USD = 59.69

# Recent daily candles (UTC days, Binance SOL/USDT):
#   2026-12-05  open 57.61  high 58.14  low 53.02  close 56.63
#   2026-12-06  open 56.62  high 63.00  low 56.49  close 61.20
#   2026-12-07  open 61.20  high 62.97  low 58.94  close 59.15
#   2026-12-08  (in progress) high 60.67, low 58.68, ~59.69 at snapshot
# Recent daily ranges: 9.6%, 11.5%, 6.8% -> typical full-day range ~7-10%.
# Recent daily lows: 53.02, 56.49, 58.94.
RECENT_DAILY_LOWS_USD = (53.02, 56.49, 58.94)
RECENT_DAILY_RANGES_PCT = (9.6, 11.5, 6.8)

# Trend: SOL -2.1% in 24h, -17.4% over 7 days, -30.8% over 30 days,
# -52.7% year to date; trading below all three daily moving averages
# (68.82 / 79.47 / 87.50), a bearish alignment with fading rebound
# momentum and an oversold-but-still-falling RSI read.
TREND_7D_PCT = -17.4
TREND_30D_PCT = -30.8

# ---------------------------------------------------------------------------
# Model: the next 24h low = reference x (1 - drift - swing)
#   drift  = 2.0%  continued slide at the recent daily pace (SOL fell
#                   ~2% in the last 24h and ~17% in the last 7 days, and
#                   sits below every daily moving average, so the path of
#                   least resistance over the next day is still down).
#   swing  = 3.4%  half of a typical ~6.8% daily range: even on a flat
#                   drift day, intraday noise alone takes price ~3.4%
#                   below the snapshot level at the session low.
#   59.69 x (1 - 0.020 - 0.034) = 59.69 x 0.946 = 56.47, rounded to the
#   nearest quarter dollar -> 56.50. That sits just above the 2026-12-06
#   low of 56.49 and inside the band of the last three daily lows
#   (53.02-58.94): a new low below today's 58.58, but no fresh
#   multi-week breakdown, which matches a grinding downtrend rather
#   than a capitulation day.
# ---------------------------------------------------------------------------
DRIFT_PCT = 2.0
SWING_PCT = 3.4

ASSET = "SOL"
CURRENCY = "USD"
WINDOW_START = "2026-12-08T14:10:00Z"
WINDOW_END = "2026-12-09T14:10:00Z"

REASONING = (
    "SOL is in a firm downtrend at the snapshot: USD 59.69 on 2026-12-08, "
    "down 2.1% in 24h, 17.4% in 7 days and 30.8% in 30 days, trading below "
    "all daily moving averages (68.82 / 79.47 / 87.50) with fading rebound "
    "momentum. The last three daily lows were 53.02, 56.49 and 58.94 with "
    "daily ranges of 9.6%, 11.5% and 6.8%. Applying a 2.0% continued drift "
    "plus a 3.4% intraday swing (half a typical daily range) to the 59.69 "
    "reference gives 56.47, rounded to 56.50: a new low below the current "
    "session low of 58.58, near the 2026-12-06 low of 56.49, consistent "
    "with a grinding downtrend rather than a capitulation flush."
)


def predict_lowest_price_usd():
    """Derive the predicted 24h low from the baked-in snapshot."""
    factor = 1.0 - DRIFT_PCT / 100.0 - SWING_PCT / 100.0
    raw = REFERENCE_PRICE_USD * factor
    # Round to the nearest quarter dollar: a prediction is a level, not
    # false precision.
    return round(raw * 4.0) / 4.0


def build_prediction():
    lowest = predict_lowest_price_usd()
    if not (0.0 < lowest < REFERENCE_PRICE_USD):
        raise ValueError("prediction must be positive and below the reference price")
    # A 24h low must also sit below the lowest low already printed in the
    # current session (58.58 on 2026-12-08); otherwise it is not a new low.
    if lowest >= 58.58:
        raise ValueError("prediction must be below the current session low of 58.58")
    return {
        "asset": ASSET,
        "currency": CURRENCY,
        "prediction": "lowest_price_next_24h_usd",
        "predicted_lowest_price_usd": lowest,
        "lowest_price_usd": lowest,
        "prediction_usd": lowest,
        "window_start": WINDOW_START,
        "window_end": WINDOW_END,
        "reference_price_usd": REFERENCE_PRICE_USD,
        "reference_time": "2026-12-08T16:26:00Z",
        "recent_daily_lows_usd": list(RECENT_DAILY_LOWS_USD),
        "recent_daily_ranges_pct": list(RECENT_DAILY_RANGES_PCT),
        "trend_7d_pct": TREND_7D_PCT,
        "trend_30d_pct": TREND_30D_PCT,
        "model": {
            "formula": "reference_price_usd * (1 - drift_pct/100 - swing_pct/100), rounded to nearest $0.25",
            "drift_pct": DRIFT_PCT,
            "swing_pct": SWING_PCT,
        },
        "reasoning": REASONING,
    }


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    prediction = build_prediction()
    text = json.dumps(prediction, indent=2, sort_keys=True) + "\n"
    path = os.path.join(output_dir, "prediction.json")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(
        "Predicted lowest SOL price in the next 24 hours: $%.2f"
        % prediction["predicted_lowest_price_usd"]
    )
    print("Wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
