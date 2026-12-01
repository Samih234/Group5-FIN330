import streamlit as st

st.title("Individual Stock Analysis")
ticker="AAPL"
data=yf.download(ticker,period="6mo"

st.write(f"Daily stock data for{ticker}")

st.dataframe(data)
