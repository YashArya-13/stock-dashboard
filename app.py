from flask import Flask, jsonify, render_template, request
import yfinance as yf
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

app = Flask(__name__)

companies = ["INFY.NS", "TCS.NS", "RELIANCE.NS"]

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- COMPANIES ----------------
@app.route("/companies")
def get_companies():
    return jsonify(companies)


# ---------------- DATA ----------------
@app.route("/data/<symbol>")
def get_data(symbol):
    df = yf.download(symbol, period="1y")

    # 🔥 FORCE REMOVE MULTIINDEX COMPLETELY
    df.columns = df.columns.get_level_values(0)

    df = df[['Open', 'Close']]

    df.reset_index(inplace=True)

    # Convert date
    df['Date'] = df['Date'].astype(str)

    # Calculations
    df['Daily Return'] = (df['Close'] - df['Open']) / df['Open']
    df['7 Day MA'] = df['Close'].rolling(7).mean()

    # Remove NaN
    df.fillna(0, inplace=True)

    df = df.tail(30)

    # 🔥 FINAL SAFE RETURN
    data = df.to_dict(orient="records")

    return jsonify(data)
# ---------------- SUMMARY ----------------
@app.route("/summary/<symbol>")
def summary(symbol):
    df = yf.download(symbol, period="1y")

    return jsonify({
        "52_week_high": float(df['Close'].max()),
        "52_week_low": float(df['Close'].min()),
        "average_close": float(df['Close'].mean())
    })


# ---------------- COMPARE ----------------
@app.route("/compare")
def compare():
    s1 = request.args.get("symbol1")
    s2 = request.args.get("symbol2")

    df1 = yf.download(s1, period="1y")
    df2 = yf.download(s2, period="1y")

    return jsonify({
        s1: float(df1['Close'].iloc[-1]),
        s2: float(df2['Close'].iloc[-1])
    })

# ---------------- PREDICT ----------------
@app.route("/predict/<symbol>")
def predict(symbol):
    df = yf.download(symbol, period="1y")

    df.columns = df.columns.get_level_values(0)
    df = df[['Close']]

    df.dropna(inplace=True)

    # Prepare data
    df['Day'] = np.arange(len(df))

    X = df[['Day']]
    y = df['Close']

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next 7 days
    future_days = np.arange(len(df), len(df) + 7).reshape(-1, 1)
    predictions = model.predict(future_days)

    return jsonify({
        "predictions": predictions.tolist()
    })

if __name__ == "__main__":
    app.run(debug=True)