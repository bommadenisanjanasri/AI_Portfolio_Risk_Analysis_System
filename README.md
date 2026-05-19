
# AI-Powered Portfolio Risk Analysis System

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/Python-3.7+-blue)

An intelligent web-based dashboard for analyzing investment portfolios using advanced risk metrics and Monte Carlo simulations. Built with Streamlit, this application helps investors understand portfolio performance, risk exposure, and expected returns.

## 🚀 Features

- **Portfolio Risk Analysis**: Comprehensive analysis of multiple stock portfolios
- **Real-time Data**: Fetch live stock data using yfinance API
- **Key Metrics**:
  - Expected Annual Return
  - Portfolio Volatility
  - Sharpe Ratio (risk-adjusted returns)
  - Value at Risk (VaR) - 95% confidence level
  
- **Visualizations**:
  - Stock Price Trends Chart
  - Correlation Heatmap between assets
  - Monte Carlo Simulation (252-day projection)
  
- **Interactive Dashboard**: User-friendly Streamlit interface for easy portfolio analysis

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies](#technologies)
- [How It Works](#how-it-works)
- [Contributing](#contributing)
- [License](#license)

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/AI_Portfolio_Risk_Analysis_System.git
cd AI_Portfolio_Risk_Analysis_System
```

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 🎯 Quick Start

Run the Streamlit application:
```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 💡 Usage

1. **Enter Stock Symbols**: Input comma-separated stock tickers (e.g., `AAPL,MSFT,GOOGL`)
2. **Select Date Range**: Choose start and end dates for historical data (default: last 365 days)
3. **Click "Analyze Portfolio"**: The application will:
   - Download historical stock data
   - Calculate portfolio metrics
   - Generate visualizations
   - Run Monte Carlo simulations

### Example Inputs
- **Stocks**: `AAPL,MSFT,TSLA,AMZN`
- **Date Range**: Last 1-2 years for reliable statistical analysis

## 📁 Project Structure

```
AI_Portfolio_Risk_Analysis_System/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── project_description.txt     # Project overview
└── interview_questions.txt     # Concept questions
```

## 🛠 Technologies

| Technology | Purpose |
|-----------|---------|
| **Python** | Core programming language |
| **Streamlit** | Web dashboard framework |
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Numerical computations |
| **Matplotlib** | Data visualization |
| **Scikit-learn** | Machine learning utilities |
| **yfinance** | Stock market data fetching |
| **Seaborn** | Statistical data visualization |

## 📊 How It Works

### 1. Data Collection
- Fetches historical stock prices via yfinance API
- Cleans and normalizes the data

### 2. Risk Metrics Calculation
- **Returns**: Calculates daily percentage changes
- **Expected Return**: Annualized mean return (mean return × 252 trading days)
- **Volatility**: Annualized standard deviation of returns
- **Sharpe Ratio**: Risk-adjusted return metric (higher is better)
- **Value at Risk**: 95th percentile loss in one trading day

### 3. Correlations
- Computes pairwise correlations between assets
- Visualizes with an interactive heatmap

### 4. Monte Carlo Simulation
- Runs 100 simulations of portfolio growth over 252 trading days
- Uses historical mean returns and volatility
- Helps visualize potential portfolio outcomes

## ✨ Key Improvements (v2.0)

- ✅ Enhanced error handling with user-friendly messages
- ✅ Default date range (last 365 days)
- ✅ Input validation for stock symbols and dates
- ✅ Data sufficiency checks before calculations
- ✅ Loading indicators for better UX
- ✅ Improved chart visualizations with labels and sizing

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This tool is for educational and informational purposes only. It should not be considered financial advice. Always consult with a qualified financial advisor before making investment decisions.

## 📧 Contact

For questions or suggestions, please open an issue on the GitHub repository.

---

**Made with ❤️ for investors and financial enthusiasts**
