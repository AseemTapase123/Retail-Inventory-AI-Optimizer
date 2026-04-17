import pandas as pd
import numpy as np
import os

def generate_retail_data():
    # Ensure data folder exists
    if not os.path.exists('data'):
        os.makedirs('data')
        
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2025-12-31', freq='D')
    products = ['Electronics', 'Grocery', 'Apparel']
    data = []

    for prod in products:
        # Give each category a different base demand
        base_demand = np.random.randint(40, 100)
        for date in dates:
            # Seasonality: Weekends (Friday-Sunday) have 30% higher sales
            multiplier = 1.3 if date.dayofweek >= 4 else 1.0
            
            # Trend: Slight growth over time
            trend = (date - dates[0]).days / 365 * 2 
            
            # Random Noise (Unexpected daily fluctuations)
            noise = np.random.normal(0, 5)
            
            sales = max(0, int(base_demand * multiplier + trend + noise))
            data.append([date, prod, sales])

    df = pd.DataFrame(data, columns=['Date', 'Product', 'Sales'])
    df.to_csv('data/retail_sales_history.csv', index=False)
    print("✅ Success: Synthetic sales data created in data/retail_sales_history.csv")

if __name__ == "__main__":
    generate_retail_data()