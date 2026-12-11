from data_fetch import get_exchange
from step1_current_day import current_day_bias
from step2_process_flow import process_flow
from step3_technical_floor import technical_floor
from step4_bias import decide_bias

def run():
    print("\n" + "="*40)
    print("  🚀 TACTICAL FLOW — ALGO TRADING")
    print("  BTC/USDT | Binance | IST (UTC+5:30)")
    print("="*40 + "\n")

    exchange = get_exchange()

    s1 = current_day_bias(exchange)
    s2 = process_flow(exchange)
    s3 = technical_floor(exchange)
    s4 = decide_bias(s1, s2, s3)

if __name__ == "__main__":
    run()