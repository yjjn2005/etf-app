#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_prices.py
야후 파이낸스에서 ETF 4종 + 원/달러 환율 현재가를 받아 prices.json 으로 저장한다.
GitHub Actions 가 30분마다 실행하며, 별도 패키지 설치 없이 표준 라이브러리만 사용한다.
"""
import json
import os
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timezone, timedelta

# ── 조회 대상 (야후 파이낸스 티커) ───────────────────────────────
SYMBOLS = {
    "QQQM":      "QQQM 나스닥100 ETF",
    "SPLG":      "SPLG S&P500 ETF",
    "SCHD":      "SCHD 배당성장 ETF",
    "069500.KS": "KODEX 200",
    "KRW=X":     "USD/KRW 환율",
}
HOSTS = ["https://query1.finance.yahoo.com", "https://query2.finance.yahoo.com"]
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
KST = timezone(timedelta(hours=9))

# prices.json 은 이 스크립트(scripts/) 의 상위 폴더(저장소 루트)에 둔다.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT  = os.path.join(ROOT, "prices.json")


def fetch_symbol(sym):
    """단일 티커의 현재가/전일종가/통화/시각을 반환. 실패 시 None."""
    last_err = None
    for host in HOSTS:
        url = f"{host}/v8/finance/chart/{urllib.parse.quote(sym)}?interval=1d&range=1d"
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=15) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                meta = data["chart"]["result"][0]["meta"]
                price = meta.get("regularMarketPrice")
                prev  = meta.get("previousClose")
                if prev is None:
                    prev = meta.get("chartPreviousClose")
                if price is None:
                    raise ValueError("regularMarketPrice 없음")
                return {
                    "name":      SYMBOLS[sym],
                    "price":     round(float(price), 4),
                    "prevClose": round(float(prev), 4) if prev is not None else None,
                    "currency":  meta.get("currency", ""),
                    "time":      meta.get("regularMarketTime"),
                }
            except Exception as e:                       # noqa: BLE001
                last_err = e
                time.sleep(1.5 * (attempt + 1))
    print(f"  [경고] {sym} 조회 실패: {last_err}", file=sys.stderr)
    return None


def load_previous():
    """기존 prices.json 을 읽어 둔다 (조회 실패 종목 보존용)."""
    try:
        with open(OUT, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:                                    # noqa: BLE001
        return {}


def main():
    prev_file = load_previous()
    prev_quotes = prev_file.get("quotes", {})

    quotes, ok = {}, 0
    for sym in SYMBOLS:
        q = fetch_symbol(sym)
        if q:
            quotes[sym] = q
            ok += 1
            print(f"  {sym:11s} {q['price']:>12,.2f} {q['currency']}")
        elif sym in prev_quotes:                          # 실패하면 직전 값 유지
            quotes[sym] = prev_quotes[sym]
            print(f"  {sym:11s} (직전 값 유지)")

    if ok == 0:
        print("모든 종목 조회 실패 — prices.json 을 갱신하지 않습니다.", file=sys.stderr)
        sys.exit(1)

    now = datetime.now(timezone.utc)
    out = {
        "updated":    now.isoformat(timespec="seconds"),
        "updatedKST": now.astimezone(KST).strftime("%m/%d %H:%M") + " KST",
        "source":     "Yahoo Finance",
        "okCount":    ok,
        "quotes":     quotes,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"저장 완료: {OUT}  ({ok}/{len(SYMBOLS)} 종목, {out['updatedKST']})")


if __name__ == "__main__":
    main()
