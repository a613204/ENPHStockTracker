from flask import Flask, jsonify, request
from flask_cors import CORS
import yfinance as yf

app = Flask(__name__)
CORS(app)

TICKER = "ENPH"


@app.route("/api/stock")
def get_stock():
    ticker = yf.Ticker(TICKER)
    info = ticker.info

    return jsonify({
        "symbol": TICKER,
        "name": info.get("shortName", "Enphase Energy"),
        "price": info.get("currentPrice") or info.get("regularMarketPrice"),
        "previousClose": info.get("previousClose"),
        "change": round(
            (info.get("currentPrice") or info.get("regularMarketPrice", 0))
            - info.get("previousClose", 0), 2
        ),
        "changePercent": round(
            ((info.get("currentPrice") or info.get("regularMarketPrice", 0))
             - info.get("previousClose", 0))
            / info.get("previousClose", 1) * 100, 2
        ),
        "dayHigh": info.get("dayHigh"),
        "dayLow": info.get("dayLow"),
        "volume": info.get("volume"),
        "marketCap": info.get("marketCap"),
        "fiftyTwoWeekHigh": info.get("fiftyTwoWeekHigh"),
        "fiftyTwoWeekLow": info.get("fiftyTwoWeekLow"),
        "currency": info.get("currency", "USD"),
    })


@app.route("/api/stock/history")
def get_history():
    period = request.args.get("period", "1mo")
    ticker = yf.Ticker(TICKER)
    hist = ticker.history(period=period)

    data = []
    for date, row in hist.iterrows():
        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "close": round(row["Close"], 2),
        })

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
