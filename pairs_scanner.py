"""
pairs_scanner.py — Standalone Statistical Pairs Arbitrage Scanner (Kalman Beta + ADF Cointegration)
Powered by QuantMatrix AI API: https://whop.com/aegis-quantitative-desk/quantmatrix-ai-crypto-signals-quant-api
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_BASE = os.getenv("QUANTMATRIX_API_BASE", "https://quantmatrix-ai-api.vercel.app").rstrip("/")
API_KEY = os.getenv("QUANTMATRIX_API_KEY", "").strip()


def scan_pairs() -> None:
    if not API_KEY:
        print("ERROR: Set QUANTMATRIX_API_KEY in .env first.")
        return

    resp = requests.get(
        f"{API_BASE}/api/v1/arbitrage/pairs/scan",
        headers={"X-API-Key": API_KEY},
        timeout=25,
    )
    if resp.status_code == 401:
        print("UNAUTHORIZED: Check your QUANTMATRIX_API_KEY.")
        return
    resp.raise_for_status()
    payload = resp.json()

    opps = payload.get("opportunities", [])
    print(f"Scanned {payload.get('total_pairs_scanned', 0)} pairs | Active Opportunities: {len(opps)}")
    for p in opps:
        print(
            f"  {p.get('pair', '-'):18s} | Decision={p.get('decision', '-'):16s} | "
            f"Z={p.get('z_score', 0):+5.2f} | Beta={p.get('kalman_beta', 0):.3f} | "
            f"HalfLife={p.get('half_life_hours', '-')}h"
        )


if __name__ == "__main__":
    scan_pairs()
