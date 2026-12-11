from data_fetch import fetch_candles, ist_day
from datetime import timedelta

def current_day_bias(exchange):
    day_start, _ = ist_day(0)
    window_end = day_start + timedelta(hours=4)

    df = fetch_candles(exchange, "1h", day_start)
    df = df[df.index < window_end]

    open_price  = round(df.iloc[0]["open"], 2)
    close_price = round(df.iloc[-1]["close"], 2)

    diff = (close_price - open_price) / open_price * 100

    if diff > 0.1:
        bias = "BULLISH"
    elif diff < -0.1:
        bias = "BEARISH"
    else:
        bias = "NEUTRAL"

    print(f"STEP 1 — CURRENT DAY")
    print(f"  Open  @ 5:30 AM : ${open_price:,}")
    print(f"  Close @ 9:30 AM : ${close_price:,}")
    print(f"  Change          : {diff:.2f}%")
    print(f"  BIAS            : {bias}")

    return {
        "open":       open_price,
        "close":      close_price,
        "change_pct": round(diff, 3),
        "bias":       bias
    }