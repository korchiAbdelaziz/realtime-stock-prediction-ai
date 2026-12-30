"""FastAPI app: REST snapshot + WebSocket live price/prediction stream."""
import asyncio, pathlib
from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from .data import fetch_prices
from .model import predict_next, moving_average

app=FastAPI(title="Real-Time Stock Prediction AI")
STATIC=pathlib.Path(__file__).resolve().parent.parent/"static"

def snapshot(symbol="AAPL"):
    data=fetch_prices(symbol)
    prices=data["prices"]
    return {**data,"price":prices[-1],"prediction":predict_next(prices),
            "moving_average_10":round(moving_average(prices),2),
            "direction":"up" if predict_next(prices)>=prices[-1] else "down"}

@app.get("/")
def home():
    return FileResponse(STATIC/"index.html")

@app.get("/api/predict/{symbol}")
def predict(symbol:str):
    return snapshot(symbol.upper())

@app.websocket("/ws/{symbol}")
async def stream(ws:WebSocket, symbol:str):
    await ws.accept()
    while True:
        await ws.send_json(snapshot(symbol.upper()))
        await asyncio.sleep(5)
