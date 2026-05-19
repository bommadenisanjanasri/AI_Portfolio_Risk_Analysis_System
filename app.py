
import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

st.title("AI-Powered Portfolio Risk Analysis System")

stocks = st.text_input("Enter Stock Symbols (comma separated)", "AAPL,MSFT,GOOGL")

# Set default dates
default_start = datetime.now() - timedelta(days=365)
default_end = datetime.now()

start_date = st.date_input("Start Date", value=default_start)
end_date = st.date_input("End Date", value=default_end)

if st.button("Analyze Portfolio"):
    # Validation
    if not stocks.strip():
        st.error("Please enter at least one stock symbol.")
        st.stop()
    
    if start_date >= end_date:
        st.error("Start date must be before end date.")
        st.stop()
    
    if (end_date - start_date).days < 2:
        st.error("Please select a date range of at least 2 days.")
        st.stop()
    
    try:
        stock_list = [s.strip() for s in stocks.split(",")]
        stock_list = [s.upper() for s in stock_list if s]  # Remove empty strings and convert to uppercase
        
        if not stock_list:
            st.error("Invalid stock symbols provided.")
            st.stop()

        # Download data with error handling
        with st.spinner("Downloading stock data..."):
            data = yf.download(stock_list, start=start_date, end=end_date, progress=False)["Close"]

        # Check if data was successfully downloaded
        if data.empty:
            st.error("No data found for the selected stocks and date range. Please check the symbols and dates.")
            st.stop()
        
        if len(data) < 2:
            st.error("Insufficient data points. Please select a longer date range.")
            st.stop()

        st.subheader("Stock Prices")
        st.line_chart(data)

        returns = data.pct_change().dropna()
        
        if returns.empty or len(returns) < 1:
            st.error("Insufficient data to calculate returns. Please select a longer date range.")
            st.stop()

        mean_returns = returns.mean()
        cov_matrix = returns.cov()

        weights = np.array([1/len(stock_list)] * len(stock_list))

        portfolio_return = np.sum(mean_returns * weights) * 252
        portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * 252, weights)))

        sharpe_ratio = portfolio_return / portfolio_volatility

        st.subheader("Portfolio Metrics")
        st.write(f"Expected Annual Return: {portfolio_return:.2f}")
        st.write(f"Portfolio Volatility: {portfolio_volatility:.2f}")
        st.write(f"Sharpe Ratio: {sharpe_ratio:.2f}")

        portfolio_daily_returns = returns.dot(weights)

        # Check if we have enough data for VaR calculation
        if len(portfolio_daily_returns) < 2:
            st.warning("Insufficient data for Value at Risk calculation.")
        else:
            confidence_level = 0.05
            var = np.percentile(portfolio_daily_returns, 5)

            st.subheader("Value at Risk (VaR)")
            st.write(f"95% Daily VaR: {var:.4f}")


        st.subheader("Correlation Heatmap")
        corr = returns.corr()

        fig, ax = plt.subplots(figsize=(8, 6))
        cax = ax.matshow(corr)
        plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
        plt.yticks(range(len(corr.columns)), corr.columns)
        fig.colorbar(cax)
        plt.tight_layout()

        st.pyplot(fig)

        st.subheader("Monte Carlo Simulation")

        simulations = 100
        days = 252

        simulation_df = pd.DataFrame()

        for x in range(simulations):
            prices = []
            prices.append(100)

            for y in range(days):
                prices.append(prices[-1] * (1 + np.random.normal(portfolio_return/days,
                                                                   portfolio_volatility/np.sqrt(days))))

            simulation_df[x] = prices

        fig2, ax2 = plt.subplots(figsize=(10, 6))
        ax2.plot(simulation_df)
        ax2.set_xlabel("Days")
        ax2.set_ylabel("Portfolio Value")
        ax2.set_title("Monte Carlo Simulation - Portfolio Value Over 252 Days")
        st.pyplot(fig2)

        st.success("Portfolio Analysis Completed Successfully")
    
    except Exception as e:
        st.error(f"An error occurred during analysis: {str(e)}")
        st.info("Please check your stock symbols and date range, then try again.")
