def decide_bias(s1, s2, s3):
    b1 = s1["bias"]
    b2 = s2["bias"]
    b3 = s3["bias"]

    print(f"\nSTEP 4 — FINAL BIAS DECISION")
    print(f"  Current Day     : {b1}")
    print(f"  Process Flow    : {b2}")
    print(f"  Technical Floor : {b3}")

    all_three = [b1, b2, b3]

    if all(b == "BULLISH" for b in all_three):
        signal     = "STRONG BUY 🟢"
        confidence = "HIGH"
    elif all(b == "BEARISH" for b in all_three):
        signal     = "STRONG SELL 🔴"
        confidence = "HIGH"
    elif all_three.count("BULLISH") == 2:
        signal     = "WEAK BUY 🟡"
        confidence = "MEDIUM"
    elif all_three.count("BEARISH") == 2:
        signal     = "WEAK SELL 🟡"
        confidence = "MEDIUM"
    else:
        signal     = "NEUTRAL — WAIT ⚪"
        confidence = "LOW"

    entry = s3["technical_floor_level"]

    if "BUY" in signal:
        tp = s2["day_high"]
        sl = round(s3["biggest_candle_open"] - s3["biggest_body_size"], 2)
    elif "SELL" in signal:
        tp = s2["day_low"]
        sl = round(s3["biggest_candle_open"] + s3["biggest_body_size"], 2)
    else:
        tp = None
        sl = None

    if tp and sl and entry:
        risk   = abs(entry - sl)
        reward = abs(tp - entry)
        rr     = round(reward / risk, 2) if risk > 0 else 0
    else:
        rr = 0

    print(f"\n{'='*40}")
    print(f"  🏆 FINAL SIGNAL : {signal}")
    if tp:
        print(f"  🎯 Entry        : ${entry:,}")
        print(f"  💰 Take Profit  : ${tp:,}")
        print(f"  🛑 Stop Loss    : ${sl:,}")
        print(f"  ⚖️  Risk:Reward  : 1:{rr}")
    print(f"{'='*40}\n")

    return {
        "signal":       signal,
        "final_signal": signal,
        "confidence":   confidence,
        "entry":        entry,
        "take_profit":  tp,
        "stop_loss":    sl,
        "risk_reward":  rr
    }