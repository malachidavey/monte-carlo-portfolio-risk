import yfinance as yf

tickers = ["AAPL", "JPM", "XOM", "JNJ"]

prices = yf.download(tickers, period="5y")

close = prices["Close"]

returns = close.pct_change().dropna()

print(returns.head())
print(returns.describe())
