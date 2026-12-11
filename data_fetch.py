import ccxt
import pandas as pd
import pytz
from datetime import datetime, timedelta

IST = pytz.timezone("Asia/Kolkata")

def get_exchange():
    exchange = ccxt.binance({"enableRateLimit": True})
    return exchange

def to_ms(dt):
    return int(dt.timestamp() * 1000)

def fetch_candles(exchange, timeframe, since_dt, limit=300):
    raw = exchange.fetch_ohlcv(
        "BTC/USDT",
        timeframe=timeframe,
        since=to_ms(since_dt),
        limit=limit
    )
    df = pd.DataFrame(raw, columns=["ts","open","high","low","close","volume"])
    df["time"] = pd.to_datetime(df["ts"], unit="ms", utc=True).dt.tz_convert(IST)
    df.set_index("time", inplace=True)
    return df

def get_current_price(exchange):
    ticker = exchange.fetch_ticker("BTC/USDT")
    return round(ticker["last"], 2)

def ist_day(offset=0):
    now = datetime.now(IST)
    base = now.replace(hour=5, minute=30, second=0, microsecond=0)
    if now < base:
        base -= timedelta(days=1)
    start = base + timedelta(days=offset)
    end = start + timedelta(hours=24)
    return start, end