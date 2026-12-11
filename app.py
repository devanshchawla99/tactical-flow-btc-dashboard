from flask import Flask, jsonify, request
from flask_cors import CORS
from data_fetch import get_exchange
from step1_current_day import current_day_bias
from step2_process_flow import process_flow
from step3_technical_floor import technical_floor
from step4_bias import decide_bias
from chatbot import get_ai_response
from datetime import datetime
import pytz

app = Flask(__name__)
CORS(app)

IST = pytz.timezone("Asia/Kolkata")

@app.route("/api/data")
def get_data():
    exchange = get_exchange()
    s1 = current_day_bias(exchange)
    s2 = process_flow(exchange)
    s3 = technical_floor(exchange)
    s4 = decide_bias(s1, s2, s3)

    return jsonify({
        "generated_at": datetime.now(IST).strftime("%d %b %Y %H:%M:%S IST"),
        "symbol":       "BTC/USDT",
        "exchange":     "Binance",
        "step1":        s1,
        "step2":        s2,
        "step3":        s3,
        "step4":        s4
    })

@app.route("/api/chat", methods=["POST"])
def chat():
    data     = request.json
    question = data.get("question", "")

    exchange = get_exchange()
    s1 = current_day_bias(exchange)
    s2 = process_flow(exchange)
    s3 = technical_floor(exchange)
    s4 = decide_bias(s1, s2, s3)

    market_data = {
        "current_price":   s3["current_price"],
        "s1_open":         s1["open"],
        "s1_close":        s1["close"],
        "s1_bias":         s1["bias"],
        "day_high":        s2["day_high"],
        "day_low":         s2["day_low"],
        "strategic_floor": s2["strategic_floor"],
        "technical_floor": s3["technical_floor_level"],
        "candle_time":     s3["biggest_candle_time"],
        "final_signal":    s4["final_signal"],
        "confidence":      s4["confidence"],
        "entry":           s4["entry"] or 0,
        "take_profit":     s4["take_profit"] or 0,
        "stop_loss":       s4["stop_loss"] or 0,
        "rr":              s4["risk_reward"]
    }

    answer = get_ai_response(question, market_data)
    return jsonify({"answer": answer})

@app.route("/")
def home():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")