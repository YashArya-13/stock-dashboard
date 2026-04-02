import yfinance as yf
import pandas as pd

def get_stock_data(symbol):
    df = yf.download(symbol, period="1y")
    df.reset_index(inplace=True)

    # Clean data
    df.dropna(inplace=True)

    # Metrics
    df['Daily Return'] = (df['Close'] - df['Open']) / df['Open']
    df['7 Day MA'] = df['Close'].rolling(window=7).mean()

    # Volatility (CUSTOM METRIC 🔥)
    df['Volatility'] = df['Daily Return'].rolling(window=7).std()

    return df

def get_summary(df):
    return {
        "52_week_high": float(df['Close'].max()),
        "52_week_low": float(df['Close'].min()),
        "average_close": float(df['Close'].mean())
    }