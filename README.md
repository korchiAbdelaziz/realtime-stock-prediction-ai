# Real-Time Stock Prediction AI Assistant

![Real-Time Stock Prediction dashboard](assets/dashboard.webp)


An online AI assistant that retrieves **live market data from the Yahoo Finance API**,
analyses price sequences with an **LSTM model design**, and streams the current
price and next-step prediction to a live dashboard through **WebSockets**.

> Educational prototype — not financial advice.

## Architecture

```text
Yahoo Finance Chart API ──► preprocessing (pandas/NumPy windows)
        │                              │
        │                     LSTM (TensorFlow/Keras, optional)
        │                     + trend-aware baseline (always runnable)
        ▼                              ▼
FastAPI REST /api/predict/{symbol}   WebSocket /ws/{symbol}
        └──────────────► live dashboard (React-ready API)
```

- **Data:** public Yahoo Finance chart endpoint, no API key. A deterministic
  fallback series keeps the demo runnable offline or if the API is unavailable.
- **Features:** sliding windows of 30 closes, min-max scaling (`make_sequences`).
- **Model:** two stacked LSTM layers (64 → 32 units) with dropout; a baseline
  forecaster serves predictions when TensorFlow is not installed.
- **Serving:** FastAPI + WebSocket push every 5 seconds; the static dashboard
  can be swapped for the React front-end without API changes.

## Quickstart

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://127.0.0.1:8000  ·  try /api/predict/AAPL
python -m tests.test_smoke
```

Docker: `docker build -t stock-ai . && docker run -p 8000:8000 stock-ai`

Optional LSTM training: uncomment `tensorflow` in `requirements.txt`, then use
`app.model.make_sequences()` + `app.model.build_lstm()`.

## Interview talking points

- "It retrieves real-time market data through the Yahoo Finance API, analyses it
  with an LSTM model, and displays predictions live through WebSockets."
- Why LSTM: it remembers patterns across a sequence of past prices.
- Why WebSocket: the server pushes updates; no polling, lower latency.
- Reliability: fallback data + baseline model mean the demo never breaks live.
- Next steps: scheduled retraining, more features (volume, RSI), backtesting,
  model registry and drift monitoring.

## Likely Q&A

**How do you preprocess the data?** Sliding windows of 30 closing prices,
min-max scaled, split chronologically to avoid look-ahead leakage.

**Why not only the baseline?** The baseline is a sanity check; the LSTM learns
non-linear temporal patterns the baseline cannot.

**How would you deploy it?** Docker image behind a cloud service, WebSocket
scaling with Redis pub/sub, periodic retraining job.

**What are the limits?** Markets are noisy; predictions are probabilistic,
evaluated with RMSE/MAE against a naive baseline, never guaranteed.
