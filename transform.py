import pandas as pd
import glob
import os

def transform():
    # 1. Find the raw file
    files = glob.glob('data/raw/oil_data_*.csv')
    if not files:
        print("No raw files found!")
        return
    latest_file = max(files, key=os.path.getctime)
    
    # 2. Load and Clean
    df = pd.read_csv(latest_file)
    df.dropna(subset=['Close'], inplace=True) # Drop missing prices
    
    # 3. Add 'Feature Engineering' (The ML part)
    df['Price_Range'] = df['High'] - df['Low']
    
    # 4. Save to Clean folder
    output_path = 'data/clean/oil_processed.csv'
    df.to_csv(output_path, index=False)
    print(f"Transformation complete! Clean data saved to {output_path}")

if __name__ == "__main__":
    transform()
