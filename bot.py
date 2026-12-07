"""
bot.py — QuantMatrix AI Crypto Signal & Telegram Alert Starter Bot
Polls QuantMatrix AI REST API for high-conviction directional setups and sends
formatted console + optional Telegram alerts.

Get your API key: https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api
Live API Docs:    https://quantmatrix-ai-api.vercel.app/docs
"""

import os
import time
import requests
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

API_BASE = os.getenv("QUANTMATRIX_API_BASE", "https://quantmatrix-ai-api.vercel.app").rstrip("/")
API_KEY = os.getenv("QUANTMATRIX_API_KEY", "").strip()
TG_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

SYMBOLS = [s.strip().upper() for s in os.getenv("SYMBOLS", "BTCUSDT,ETHUSDT,SOLUSDT,BNBUSDT").split(",") if s.strip()]
MIN_SCORE = int(os.getenv("MIN_EXECUTION_SCORE", "70"))
POLL_SECONDS = int(os.getenv("POLL_SECONDS", "60"))


def send_telegram(text: str) -> None:
    if not TG_TOKEN or not TG_CHAT_ID:
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage",
            json={"chat_id": TG_CHAT_ID, "text": text, "parse_mode": "HTML"},
            timeout=8,
        )
    except Exception as exc:
        print(f"[Telegram Warning] {exc}")


def fetch_directional_signal(symbol: str) -> dict:
    url = f"{API_BASE}/api/v1/signals/directional"
    headers = {"X-API-Key": API_KEY}
    resp = requests.get(url, params={"symbol": symbol}, headers=headers, timeout=15)
    if resp.status_code == 401:
        raise PermissionError(
            "Invalid or missing QUANTMATRIX_API_KEY. "
            "Subscribe at: https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api"
        )
    resp.raise_for_status()
    return resp.json()


def main() -> None:
    if not API_KEY:
        print("ERROR: Set QUANTMATRIX_API_KEY in your .env file first.")
        print("Get a key: https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api")
        return

    print(f"[QuantMatrix Bot] Watching {SYMBOLS} | Min Score={MIN_SCORE} | Interval={POLL_SECONDS}s")
    last_alerted = {}

    while True:
        now_utc = datetime.now(timezone.utc).strftime("%H:%M:%S UTC")
        for sym in SYMBOLS:
            try:
                data = fetch_directional_signal(sym)
                action = str(data.get("action", "NEUTRAL")).upper()
                score = float(data.get("execution_score", 0))
                price = data.get("current_price", "-")
                conf = data.get("confidence_pct", "-")

                print(f"[{now_utc}] {sym:8s} | {action:7s} | Score={score:5.1f} | Conf={conf}% | Price={price}")

                if action in ("LONG", "SHORT") and score >= MIN_SCORE:
                    sig_key = f"{sym}:{action}"
                    if last_alerted.get(sym) != sig_key:
                        last_alerted[sym] = sig_key
                        msg = (
                            f"<b>QuantMatrix AI Signal</b>\n"
                            f"Symbol: <b>{sym}</b>\n"
                            f"Action: <b>{action}</b>\n"
                            f"Score: {score:.1f}/100 ({conf}%)\n"
                            f"Price: {price}"
                        )
                        send_telegram(msg)
            except PermissionError as pe:
                print(f"[AUTH ERROR] {pe}")
                return
            except Exception as exc:
                print(f"[{now_utc}] {sym} error: {exc}")

        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
