"""Yahoo Finance live data with a deterministic fallback."""
import json, math, time, urllib.request

def fetch_prices(symbol="AAPL", range_="5d", interval="15m"):
    url=(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
         f"?range={range_}&interval={interval}")
    try:
        req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            payload=json.loads(r.read().decode())
        result=payload["chart"]["result"][0]
        closes=[c for c in result["indicators"]["quote"][0]["close"] if c]
        if len(closes)>=30:
            return {"symbol":symbol,"source":"yahoo_finance","prices":[float(c) for c in closes]}
    except Exception:
        pass
    # Fallback: reproducible synthetic series so the demo always runs offline.
    base=190.0
    prices=[round(base+8*math.sin(i/7)+i*0.08,2) for i in range(120)]
    return {"symbol":symbol,"source":"fallback_sample","prices":prices}
