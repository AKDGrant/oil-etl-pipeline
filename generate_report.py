import pandas as pd
import matplotlib.pyplot as plt
import os

def create_chart():
    path = 'data/clean/oil_processed.csv'
    if not os.path.exists(path):
        print("Data not found!")
        return

    df = pd.read_csv(path)
    df['Datetime'] = pd.to_datetime(df['Datetime'])

    plt.figure(figsize=(12, 7))
    
    # We'll just plot the first ticker to keep it clean, or you can loop
    for ticker in df['Ticker'].unique():
        subset = df[df['Ticker'] == ticker]
        plt.plot(subset['Datetime'], subset['Close'], label=f'{ticker} Price', alpha=0.4)
        plt.plot(subset['Datetime'], subset['MA_3hr'], label=f'{ticker} 3hr Trend', linewidth=2)

    plt.title('Oil & Gas: Raw Price vs. Moving Average')
    plt.xlabel('Time')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig('oil_report.png')
    print("Success! Chart updated with Moving Averages.")

if __name__ == "__main__":
    create_chart()
