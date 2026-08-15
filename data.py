import yfinance as yf
import pandas as pd
import numpy as np
import streamlit as st
from stocks import NIFTY30

@st.cache_data(ttl=30)   # refresh every 30 seconds
def get_live_prices():
    """Fetch live prices for all 30 stocks."""
    tickers = list(NIFTY30.keys())
    try:
        data = yf.download(tickers, period="2d", interval="1m",
                           group_by="ticker", progress=False, threads=True)
        result = {}
        for ticker in tickers:
            try:
                if len(tickers) == 1:
                    df = data
                else:
                    df = data[ticker]
                if df.empty:
                    continue
                df = df.dropna(subset=["Close"])
                price     = float(df["Close"].iloc[-1])
                prev      = float(df["Close"].iloc[0])
                change    = price - prev
                change_pct= (change / prev) * 100 if prev else 0
                result[ticker] = {
                    "price":      round(price, 2),
                    "change":     round(change, 2),
                    "change_pct": round(change_pct, 2),
                    "volume":     int(df["Volume"].iloc[-1]) if "Volume" in df else 0,
                }
            except Exception:
                pass
        return result
    except Exception as e:
        return {}

@st.cache_data(ttl=3600)   # refresh every hour
def get_historical(tickers: list, period: str = "2y"):
    """Fetch historical closing prices for optimization."""
    try:
        raw = yf.download(tickers, period=period, progress=False,
                          group_by="ticker", threads=True)
        if len(tickers) == 1:
            closes = raw[["Close"]].rename(columns={"Close": tickers[0]})
        else:
            closes = pd.DataFrame({t: raw[t]["Close"] for t in tickers
                                   if t in raw.columns.get_level_values(0)})
        closes = closes.dropna()
        return closes
    except Exception:
        return pd.DataFrame()

def compute_stats(closes: pd.DataFrame):
    """Daily returns, mean annual return, covariance matrix."""
    returns = closes.pct_change().dropna()
    mean_ret = returns.mean() * 252          # annualised
    cov      = returns.cov() * 252           # annualised
    return returns, mean_ret, cov
