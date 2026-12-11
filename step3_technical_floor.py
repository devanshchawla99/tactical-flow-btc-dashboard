from data_fetch import fetch_candles, ist_day, get_current_price
from datetime import timedelta

def technical_floor(exchange):
    prev_start, _ = ist_day(-1)

    ny_start = prev_start.replace(hour=20, minute=30)
    ny_end   = ny_start + timedelta(hours=5)

    df = fetch_candles(exchange, "1h", ny_start)
    df = df[(df.index >= ny_start) & (df.index < ny_end)]

    df["body"]  = abs(df["close"] - df["open"])
    biggest     = df.loc[df["body"].idxmax()]
    candle_time = df["body"].idxmax()
    candle_bias = "BULLISH" if biggest["close"] >= biggest["open"] else "BEARISH"

    # TECHNICAL FLOOR = Opening price of biggest NY candle
    technical_floor_level = round(biggest["open"], 2)
    current_price         = get_current_price(exchange)

    diff = (current_price - technical_floor_level) / technical_floor_level * 100

    if diff > 0.1:
        bias = "BULLISH"
    elif diff < -0.1:
        bias = "BEARISH"
    else:
        bias = "NEUTRAL"

    print(f"\nSTEP 3 — TECHNICAL FLOOR (NY Session)")
    print(f"  NY Session          : 8:30 PM → 1:30 AM IST")
    print(f"  Biggest Candle      : {candle_time.strftime('%d %b %Y %I:%M %p IST')}")
    print(f"  Candle Open         : ${biggest['open']:,.2f}")
    print(f"  Candle Close        : ${biggest['close']:,.2f}")
    print(f"  Body Size           : ${biggest['body']:,.2f}")
    print(f"  ⚡ TECHNICAL FLOOR  : ${technical_floor_level:,}")
    print(f"  Current Price       : ${current_price:,}")
    print(f"  BIAS                : {bias}")

    return {
        "technical_floor_level": technical_floor_level,
        "current_price":         current_price,
        "biggest_candle_time":   candle_time.strftime("%d %b %Y %I:%M %p IST"),
        "biggest_candle_open":   round(biggest["open"], 2),
        "biggest_candle_close":  round(biggest["close"], 2),
        "biggest_body_size":     round(biggest["body"], 2),
        "candle_bias":           candle_bias,
        "tf_bias":               bias,
        "bias":                  bias,
        "diff_pct":              round(diff, 3)
    }