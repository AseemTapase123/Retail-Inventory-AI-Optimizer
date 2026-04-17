import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.engine import calculate_inventory_metrics

# Page Config
st.set_page_config(page_title="Retail AI Optimizer", layout="wide")
st.title("🛒 Retail Forecasting & Inventory Optimization")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv('data/retail_sales_history.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("Control Panel")
selected_product = st.sidebar.selectbox("Select Product Category", df['Product'].unique())
lead_time = st.sidebar.slider("Supplier Lead Time (Days)", 1, 14, 3)

# Data Processing
prod_data = df[df['Product'] == selected_product].sort_values('Date')
recent_data = prod_data.tail(30) # Last 30 days for forecasting

# Calculate Metrics
avg_sales = recent_data['Sales'].mean()
std_sales = recent_data['Sales'].std()
s_stock, r_point = calculate_inventory_metrics(avg_sales, std_sales, lead_time)

# --- UI LAYOUT ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Predicted Daily Demand", f"{int(avg_sales)} units")
with col2:
    st.metric("Safety Stock (Buffer)", f"{s_stock} units")
with col3:
    st.metric("Reorder Point (ROP)", f"{r_point} units")

st.divider()

# Visualization
st.subheader(f"Historical Sales Trend: {selected_product}")
fig, ax = plt.subplots(figsize=(10, 4))
sns.lineplot(data=prod_data.tail(90), x='Date', y='Sales', ax=ax, color='#1f77b4')
plt.xticks(rotation=45)
st.pyplot(fig)

# Inventory Status Simulation
st.subheader("Inventory Action Plan")
current_stock = st.number_input("Enter Current Warehouse Stock", value=int(r_point + 10))

if current_stock <= r_point:
    st.error(f"🚨 ACTION REQUIRED: Stock is below Reorder Point ({r_point}). Place an order immediately!")
else:
    st.success("✅ Stock levels are healthy. No immediate action needed.")

# Documentation for Recruiters
with st.expander("See Business Logic (How this works)"):
    st.write("""
    - **Demand Forecasting:** Uses a 30-day rolling average to predict future daily sales.
    - **Safety Stock:** Calculated using standard deviation to account for sales volatility.
    - **Reorder Point:** Uses the formula $(Daily Sales \times Lead Time) + Safety Stock$.
    """)