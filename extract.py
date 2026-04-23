import yfinance as yf
import pandas as pd
from datetime import datetime
import os

def extract():
    commodities = ["CL=F", "BZ=F", "NG=F"]
    print("Connecting to Yahoo Finance...")
    data = yf.download(commodities, period="5d", interval="1h")
    df = data.stack(level=1).reset_index()
    df.rename(columns={'level_1': 'Ticker'}, inplace=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"data/raw/oil_data_{timestamp}.csv"
    df.to_csv(filename, index=False)
    print(f"Success! Data saved to {filename}")

if __name__ == "__main__":
    extract()
