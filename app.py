import streamlit as st 
import yfinance as yf
import pandas as pd
import requests
import time

st.title("📈 Real-Time Stock Price Tracker")

stock_symbols = st.text_input("Enter Stock Symbols", "AAPL, TSLA, NVDA")

stock_list = [symbol.strip().upper() for symbol in stock_symbols.split(",")]

def get_stock_data(symbols):
    data = []
    for symbol in symbols:
        try:
            stock = yf.Ticker(symbol)
            hist = stock.history(period = "1d")
            if not hist.empty:
                latest_price = hist["Close"].iloc[-1]
                data.append({"Symbol": symbol,"Price ($)": round(latest_price, 2)})
        except Exception as e:
            st.error(f"Error fetching {symbol}: {e}")
    return pd.DataFrame(data)

def get_stock_chart(symbol):
    stock = yf.Ticker(symbol)
    hist = stock.history(period="1mo")
    if not hist.empty:
        return hist[['Close']]
    return None

def get_stock_news(symbol):
    url = f"https://query1.finance.yahoo.com/v1/finance/search?q={symbol}"
    response = requests.get(url)
    if response.status_code == 200:
        news_data = response.json()
        news_items = news_data.get("news", [])
        return [{"title": item["item"], "link": item["link"]} for item in news_items[:5]]
    return []

auto_refresh = st.checkbox("Auto-refresh every 10 seconds")

if st.button("Get Stock Prices") or auto_refresh:
    while True:
        stock_data = get_stock_data(stock_list)
        if not stock_data.empty:
            st.write("### 📊 Live Stock Prices")
            st.dataframe(stock_data, use_container_width=True)
        
        st.write("### 📈 Stock Price Trends (Last 1 Month)")
        for stock in stock_list:
            chart_data = get_stock_chart(stock)
            if chart_data is not None:
                st.line_chart(chart_data)
                
        st.write("### 📰 Latest Stock News")
        for stock in stock_list:
            st.subheader(f"🔍 {stock} News")
            news = get_stock_news(stock)
            if news:
                for item in news:
                    st.markdown(f"-[{item['title']}]({item['link']})")
            else:
                st.write("No recent news available")
        if not auto_refresh:
            break
        time.sleep(10)
        st.rerun()
        