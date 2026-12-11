import os
import requests
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"


def get_ai_response(question, market_data):
    if not GEMINI_API_KEY:
        return "⚠️ GEMINI_API_KEY is missing. Add it to your .env file."

    try:
        prompt = f"""You are NOVA — expert AI crypto trading assistant. Use emojis. Be short and clear.

LIVE DATA:
- Price: ${market_data['current_price']:,}
- Signal: {market_data['final_signal']}
- Confidence: {market_data['confidence']}
- Entry: ${market_data['entry']:,}
- Take Profit: ${market_data['take_profit']:,}
- Stop Loss: ${market_data['stop_loss']:,}
- Risk Reward: 1:{market_data['rr']}
- Day Bias: {market_data['s1_bias']}

User: {question}"""

        response = requests.post(
            GEMINI_URL,
            json={
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.2, "maxOutputTokens": 300},
            },
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": GEMINI_API_KEY,
            },
            timeout=30,
        )

        data = response.json()
        if "candidates" in data:
            return data["candidates"][0]["content"]["parts"][0]["text"]
        return "⚠️ NOVA couldn't get an answer right now. Please try again."
    except Exception:
        return "⚠️ NOVA is unavailable right now. Please try again."