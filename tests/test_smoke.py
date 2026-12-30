from app.data import fetch_prices
from app.model import predict_next, make_sequences

def test_fetch_or_fallback():
    d=fetch_prices("AAPL")
    assert len(d["prices"])>=30 and d["source"] in {"yahoo_finance","fallback_sample"}

def test_prediction():
    assert predict_next([100+i for i in range(40)])>130

if __name__=="__main__":
    test_fetch_or_fallback(); test_prediction(); print("smoke tests passed")
