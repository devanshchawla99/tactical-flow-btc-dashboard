from data_fetch import fetch_candles, ist_day

def process_flow(exchange):
    prev_start, prev_end = ist_day(-1)

    df = fetch_candles(exchange, "1h", prev_start)
    df = df[df.index < prev_end]

    day_high    = round(df["high"].max(), 2)
    day_low     = round(df["low"].min(), 2)
    open_price  = round(df.iloc[0]["open"], 2)
    close_price = round(df.iloc[-1]["close"], 2)

    # STRATEGIC FLOOR = (Highest + Lowest) / 2
    strategic_floor = round((day_high + day_low) / 2, 2)

    diff = (close_price - open_price) / open_price * 100

    if diff > 0.1:
        bias = "BULLISH"
    elif diff < -0.1:
        bias = "BEARISH"
    else:
        bias = "NEUTRAL"

    print(f"\nSTEP 2 — PROCESS FLOW (Previous Day)")
    print(f"  Day High        : ${day_high:,}")
    print(f"  Day Low         : ${day_low:,}")
    print(f"  Strategic Floor : ${strategic_floor:,}")
    print(f"  Prev Bias       : {bias}")

    return {
        "day_high":        day_high,
        "day_low":         day_low,
        "day_open":        open_price,
        "day_close":       close_price,
        "strategic_floor": strategic_floor,
        "prev_bias":       bias,
        "bias":            bias
    }