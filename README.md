# 🛒 Retail Sales Forecasting & Inventory Optimization System

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io/)

## 📌 Project Overview
This project is an industry-aligned **Decision Support System** designed to help retail managers minimize "Stockouts" and reduce "Overstocking." By combining **Time-Series Forecasting** with **Inventory Operations Research**, the system predicts demand and calculates the exact **Reorder Point (ROP)**.

## 🚀 Key Features
- **Demand Forecasting:** Uses rolling averages and statistical volatility to predict daily sales.
- **Inventory Optimization:** Implements Safety Stock logic based on a **95% Service Level**.
- **Interactive Dashboard:** A Streamlit-based UI to simulate lead times and current stock levels.
- **Automated Alerts:** Visual indicators (Red/Green) telling managers when to place orders.

## 🛠 Tech Stack
- **Languages:** Python
- **Libraries:** Pandas, NumPy, Scikit-Learn, Matplotlib
- **Deployment:** Streamlit

## 📂 Project Structure
- `src/`: Core logic for data generation and inventory math.
- `app.py`: The interactive web dashboard.
- `data/`: Historical sales records.

## 📊 Visual Proof (Screenshots)
![Dashboard Alert](images/inventory_alert.png)
*Figure 1: Automated replenishment alert system.*

## ⚙️ Installation & Usage
1. Clone the repo: `git clone https://github.com/AseemTapase123/Retail-Inventory-AI-Optimizer.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`

## 📧 Contact
Aseem Tapase
