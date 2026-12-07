# QuantMatrix AI — Crypto Signals & Pairs Arbitrage Starter Bot

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](LICENSE)
[![API Docs](https://img.shields.io/badge/Live%20API%20Docs-Swagger-0EA5E9)](https://quantmatrix-ai-api.vercel.app/docs)
[![Get API Key](https://img.shields.io/badge/Get%20API%20Key-Whop-FF6243)](https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api)

Lightweight, open-source Python starter bot & Telegram alert engine powered by the **QuantMatrix AI Institutional Crypto Intelligence API**.

Scan top Binance Futures pairs in real time for:
- **3-Gate Directional Quant Signals** (`LONG` / `SHORT`, dynamic ATR Stop-Loss, `1.5R` / `3.0R` targets, execution score `0–100`)
- **Statistical Pairs Arbitrage** (ADF Cointegration, Kalman Filter Beta, Z-Score & Ornstein-Uhlenbeck Half-Life)
- **SMC Liquidity Sweep & Stop-Hunt Radar**
- **Real-Time Liquidation Hunt & Wick Sniper Dip Scanner**

---

## Quick Start (2 Minutes)

### 1. Get Your API Key
Subscribe on Whop to receive your personal `X-API-Key` immediately:
👉 **[Get QuantMatrix AI API Key](https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api)**

*(Explore all endpoints & schemas first at the live [Interactive Swagger Docs](https://quantmatrix-ai-api.vercel.app/docs).)*

### 2. Install & Run
```bash
git clone https://github.com/z45efeylmz-prog/quantmatrix-crypto-signal-bot.git
cd quantmatrix-crypto-signal-bot
pip install -r requirements.txt
cp .env.example .env
```

Add your `QUANTMATRIX_API_KEY` (and optional `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID`) to `.env`, then run:

```bash
# Run real-time directional + liquidation alert bot
python bot.py

# Or run the standalone Kalman/ADF Pairs Arbitrage scanner
python pairs_scanner.py
```

---

## Example Output

```json
{
  "symbol": "BTCUSDT",
  "action": "LONG",
  "execution_score": 90,
  "confidence_pct": 85.5,
  "stop_loss": 84120.5,
  "take_profit_1": 87450.0,
  "take_profit_2": 90100.0
}
```

---

## Supported Endpoints

| Feature | Endpoint |
| :--- | :--- |
| Directional Quant Signals | `GET /api/v1/signals/directional?symbol=BTCUSDT` |
| Full AI Trading Plan | `GET /api/v1/signals/plan?symbol=BTCUSDT` |
| SMC Liquidity Sweep Radar | `GET /api/v1/signals/smc-liquidity?symbol=APTUSDT` |
| Liquidation Hunt Radar | `GET /api/v1/signals/liquidation-radar` |
| Wick Sniper Dip Scanner | `GET /api/v1/signals/wick-sniper` |
| Statistical Pairs Arbitrage | `GET /api/v1/arbitrage/pairs/scan` |
| Volatility & Microstructure | `GET /api/v1/analytics/volatility?symbol=BTCUSDT` |

---

## Disclaimer
This repository is provided for educational and research purposes only and does not constitute financial advice. Always test thoroughly before trading live capital.
