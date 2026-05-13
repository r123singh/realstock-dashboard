# Real-Time Stock Dashboard

A simple, real-time stock dashboard built with Python. Retrieve and track live stock prices, view a 1-month price chart, and see the latest stock news for any ticker, auto-refreshing every 10 seconds.

![screenshot](assets/1.png)
|:--:|
 | Home Page |
 ![screenshot](assets/2.png)
 |:--:|
 | Stock Price Trends |

## Features

- Live updates for selected stock symbols
- 1-month interactive price chart
- Latest news headlines from Yahoo Finance
- Auto-refresh every 10 seconds

## Requirements

- Python 3.7+
- `yfinance`
- `streamlit`
- `requests`
- `pandas`
- `matplotlib`

Install dependencies using:
```
pip install -r requirements.txt
```

## Usage

1. Clone the repository:
   ```
   git clone https://github.com/r123singh/realtime-stock-dashboard.git
   cd realtime-stock-dashboard
   ```

2. Install dependencies (see above).

3. Run the app:
   ```
   streamlit run app.py
   ```

4. Enter stock symbols (e.g., AAPL, MSFT) when prompted.

## Project Structure

- `app.py`: Main Streamlit application.
- `requirements.txt`: Python dependencies.
- `README.md`: Project overview.