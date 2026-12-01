import streamlit as st

st.title("Individual Stock Analysis")
ticker="AAPL"
data=yf.download(ticker,period="6mo")

st.write(f"Daily stock data for{ticker}")

st.dataframe(data)

closing_prices=data["Close"]

st.dataframe(closing_prices)

st.line_chart(closing_prices)

current_price=closing_prices.iloc[-1]
ma20=closing_prices.rolling(window=20).mean().iloc[-1]
ma50=closing_prices.rolling(window=50).mean().iloc[-1]
                    
st.subheader("Stock Metrics")
st.write(f"Current Stock Price:${current_price:.2f}")
st.write(f"20-Day Moving Average: ${ma20:.2f}")
st.write(f"50-Day Moving Average: ${ma50:.2f}")

st.subheader("Closing Price Series")
st.dataframe(closing_prices)

             st.line_chart(closing_prices)
