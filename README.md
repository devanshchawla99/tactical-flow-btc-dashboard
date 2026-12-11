# Tactical Flow — Algorithmic BTC/USDT Trading Dashboard

A Flask dashboard that pulls live BTC/USDT market data from Binance and runs a rule-based, four-step strategy to produce a trade signal with entry, take-profit, stop-loss and risk-reward, plus a Gemini-powered AI assistant (NOVA).

![Dashboard](screenshot.png)

## How the strategy works

All times are in IST (UTC+5:30). A trading "day" runs from 5:30 AM to 5:30 AM IST the next morning, which matches the 00:00 UTC daily candle. The strategy uses 1-hour BTC/USDT candles.

**Step 1: Current-day bias**
Compares the price at 5:30 AM IST with the price at 9:30 AM IST today.
- Change above +0.1% → **BULLISH**
- Change below −0.1% → **BEARISH**
- Anything in between → **NEUTRAL**

**Step 2: Previous-day range (Process Flow)**
Looks at the full previous day and records:
- Day high and day low
- **Strategic Floor** = (day high + day low) / 2
- Previous-day bias: the day's open-to-close change, using the same ±0.1% rule

**Step 3: Technical Floor (New York session)**
Scans the 1-hour candles of the previous New York session (8:30 PM to 1:30 AM IST) and finds the candle with the biggest body (|close − open|).
- **Technical Floor** = the opening price of that candle
- Bias = current live price compared with the Technical Floor, using the same ±0.1% rule

**Step 4: Final signal**
Combines the three biases:

| Biases | Signal | Confidence |
|---|---|---|
| All 3 bullish | STRONG BUY | High |
| All 3 bearish | STRONG SELL | High |
| 2 of 3 bullish | WEAK BUY | Medium |
| 2 of 3 bearish | WEAK SELL | Medium |
| Anything else | NEUTRAL — WAIT | Low |

For a BUY or SELL signal, it also calculates trade levels:
- **Entry** = Technical Floor
- **Take-profit** = previous-day high (buy) or previous-day low (sell)
- **Stop-loss** = biggest candle's open minus its body size (buy), or plus its body size (sell)
- **Risk-reward** = |take-profit − entry| / |entry − stop-loss|

## Features

- **Live Binance data via CCXT.** It uses public market data only, so no exchange API keys are needed.
- **Dashboard.** Shows all four steps and the final signal, with a manual refresh button and automatic refresh every 5 minutes.
- **NOVA AI assistant.** A chat window powered by Google Gemini that answers questions using the live signal data (price, signal, confidence, entry, take-profit, stop-loss, risk-reward and day bias).
- **Command-line mode.** `main.py` runs the same four steps and prints the result in the terminal.

## Tech stack

Python · Flask · CCXT · pandas · pytz · Gemini API · HTML / CSS / JavaScript

## Project structure

```
app.py                    Flask server: /api/data (signal) and /api/chat (NOVA)
main.py                   Runs the strategy in the terminal
data_fetch.py             Binance connection, candle fetching, IST day windows
step1_current_day.py      Step 1: current-day bias
step2_process_flow.py     Step 2: previous-day range and Strategic Floor
step3_technical_floor.py  Step 3: New York session Technical Floor
step4_bias.py             Step 4: final signal and trade levels
chatbot.py                NOVA assistant (Gemini API)
static/index.html         Dashboard front end
```

## Setup

```bash
git clone https://github.com/devanshchawla99/tactical-flow-btc-dashboard.git
cd tactical-flow-btc-dashboard

python -m venv venv
# Windows: venv\Scripts\activate
# macOS / Linux: source venv/bin/activate

pip install -r requirements.txt

# Copy the example env file and add your Gemini API key
# Windows: copy .env.example .env
# macOS / Linux: cp .env.example .env
# then edit .env:  GEMINI_API_KEY=your_key_here

python app.py
```

Then open **http://localhost:5000** in your browser.

The Gemini key is used only by the NOVA assistant. The dashboard and signals work without it.

## Disclaimer

This is an educational project and is not financial advice. The signals come from a simple rule-based strategy and have not been backtested. Don't use them for real trading decisions.
