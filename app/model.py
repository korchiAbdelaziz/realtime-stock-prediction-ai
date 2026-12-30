"""Baseline predictor + optional TensorFlow/Keras LSTM architecture.

The baseline keeps the prototype runnable everywhere. When TensorFlow is
installed, build_lstm() returns the production-style sequence model.
"""
import math

def moving_average(prices, window=10):
    return sum(prices[-window:])/min(window,len(prices))

def predict_next(prices):
    """Trend-aware exponential smoothing baseline (next-step forecast)."""
    if len(prices)<2:
        return prices[-1] if prices else 0.0
    alpha=0.35
    level=prices[0]
    for p in prices[1:]:
        level=alpha*p+(1-alpha)*level
    trend=(prices[-1]-prices[-10])/9 if len(prices)>=10 else prices[-1]-prices[-2]
    return round(level+trend,2)

def make_sequences(prices, window=30):
    """Sliding windows for LSTM training: X=[t-window:t], y=t. Uses numpy if present."""
    try:
        import numpy as np
        data=np.array(prices,dtype="float32")
        lo,hi=data.min(),data.max()
        scaled=(data-lo)/((hi-lo) or 1)
        X,y=[],[]
        for i in range(window,len(scaled)):
            X.append(scaled[i-window:i]); y.append(scaled[i])
        return np.array(X).reshape(-1,window,1), np.array(y), (lo,hi)
    except ImportError:
        return [], [], (min(prices),max(prices))

def build_lstm(window=30):
    """LSTM architecture (requires optional tensorflow extra)."""
    from tensorflow.keras import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
    model=Sequential([
        LSTM(64,return_sequences=True,input_shape=(window,1)),
        Dropout(0.2),
        LSTM(32),
        Dropout(0.2),
        Dense(1),
    ])
    model.compile(optimizer="adam",loss="mse")
    return model
