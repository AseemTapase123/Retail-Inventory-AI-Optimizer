import numpy as np

def calculate_inventory_metrics(avg_daily_sales, std_dev_sales, lead_time=3):
    """
    Business Logic for Inventory Optimization.
    lead_time: Days it takes for the supplier to deliver.
    """
    # Service Level Factor (1.645 = 95% confidence you won't run out of stock)
    z_score = 1.645
    
    # 1. Safety Stock = Z * Sigma * Sqrt(Lead Time)
    safety_stock = int(z_score * std_dev_sales * np.sqrt(lead_time))
    
    # 2. Reorder Point (ROP) = (Demand during Lead Time) + Safety Stock
    reorder_point = int((avg_daily_sales * lead_time) + safety_stock)
    
    return safety_stock, reorder_point