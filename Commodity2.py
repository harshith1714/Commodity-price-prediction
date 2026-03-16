#!/usr/bin/env python3
"""
Multi-Commodity Price Prediction (Enhanced Version)
---------------------------------------------------
✅ Auto-selects dataset based on commodity
✅ Predicts modal price for given market & date
✅ Shows contextual insights and historical visualization
✅ Displays historical summary (min, max, avg)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
import os
warnings.filterwarnings("ignore")

# ================================================================
# 1️⃣ Commodity dataset mapping
# ================================================================
commodity_files = {
    'rice': 'rice.csv',
    'wheat': 'wheat.csv',
    'onion': 'onion.csv',
    'potato': 'potato.csv',
    'tomato': 'tomato.csv'
}

# Ask user for commodity
commodity_input = input("🍅 Enter Commodity (rice/wheat/onion/potato/tomato): ").strip().lower()
if commodity_input not in commodity_files:
    raise ValueError(f"Invalid commodity: {commodity_input}")

csv_file = commodity_files[commodity_input]
if not os.path.exists(csv_file):
    raise FileNotFoundError(f"CSV file not found: {csv_file}")

print(f"\n📂 Loading data from: {csv_file}")
df = pd.read_csv(csv_file)
df.columns = df.columns.str.strip()

# ================================================================
# 2️⃣ Preprocessing
# ================================================================
df['Price_Date'] = pd.to_datetime(df['Price_Date'], errors='coerce')
df = df.dropna(subset=['Price_Date', 'Modal_Price'])
df['Market Name'] = df['Market Name'].astype(str).str.strip()
df['District Name'] = df['District Name'].astype(str).str.strip()
df['Commodity'] = df['Commodity'].astype(str).str.strip()

# Date features
df['Year'] = df['Price_Date'].dt.year
df['Month'] = df['Price_Date'].dt.month
df['Day'] = df['Price_Date'].dt.day
df['WeekOfYear'] = df['Price_Date'].dt.isocalendar().week

# ================================================================
# 3️⃣ Encode categorical variables
# ================================================================
df = pd.get_dummies(df, columns=['Market Name', 'District Name', 'Commodity'], drop_first=True)

# ================================================================
# 4️⃣ Features & target
# ================================================================
drop_cols = ['STATE', 'Price_Date', 'Modal_Price']
feature_cols = [c for c in df.columns if c not in drop_cols]
X = df[feature_cols]
y = df['Modal_Price']

# ================================================================
# 5️⃣ Train/test split
# ================================================================
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=True, random_state=42)

# ================================================================
# 6️⃣ Train Random Forest
# ================================================================
print("\n🌱 Training Random Forest Model...")
model = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# ================================================================
# 7️⃣ Evaluate model
# ================================================================
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
print("\n📊 Model Evaluation Metrics:")
print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R²   : {r2:.3f}")

# ================================================================
# 8️⃣ User input for market & date
# ================================================================
market_input = input("\n🏪 Enter Market Name: ").strip()
date_input = input("📅 Enter Date for Prediction (YYYY-MM-DD): ").strip()
predict_date = pd.to_datetime(date_input, errors='coerce')
if pd.isna(predict_date):
    raise ValueError("Invalid date entered.")

# ================================================================
# 9️⃣ Prepare input for prediction
# ================================================================
sample = {
    'Year': predict_date.year,
    'Month': predict_date.month,
    'Day': predict_date.day,
    'WeekOfYear': predict_date.isocalendar().week
}

# Add dummy columns
for col in feature_cols:
    if col not in sample:
        sample[col] = 0

# Activate market & commodity dummies
market_col = [c for c in feature_cols if c.startswith('Market Name_') and market_input.lower() in c.lower()]
for mc in market_col:
    sample[mc] = 1
commodity_col = [c for c in feature_cols if c.startswith('Commodity_') and commodity_input.lower() in c.lower()]
for cc in commodity_col:
    sample[cc] = 1

X_new = pd.DataFrame([sample])
X_new = X_new[feature_cols]

# ================================================================
# 10️⃣ Predict
# ================================================================
pred_price = model.predict(X_new)[0]

# ================================================================
# 11️⃣ Historical data and insights
# ================================================================
hist_df = df.copy()
market_mask = hist_df.filter(like=market_input, axis=1).sum(axis=1) > 0
hist_df = hist_df[market_mask]

print("\n" + "="*55)
print(f"📈 Commodity Price Prediction Report")
print("="*55)
print(f"🧺 Commodity   : {commodity_input.capitalize()}")
print(f"🏪 Market Name : {market_input}")
print(f"📅 Prediction Date : {predict_date.date()}")
print("-"*55)
print(f"💰 Predicted Modal Price : ₹{pred_price:.2f}")

if not hist_df.empty:
    min_price = hist_df['Modal_Price'].min()
    max_price = hist_df['Modal_Price'].max()
    avg_price = hist_df['Modal_Price'].mean()
    last_week_avg = hist_df.tail(7)['Modal_Price'].mean()
    change = ((pred_price - last_week_avg) / last_week_avg) * 100

    trend = "📈 Increasing" if change > 0 else "📉 Decreasing"
    print(f"📊 Historical Summary ({market_input}):")
    print(f"   ▪️ Min Price : ₹{min_price:.2f}")
    print(f"   ▪️ Max Price : ₹{max_price:.2f}")
    print(f"   ▪️ Avg Price : ₹{avg_price:.2f}")
    print(f"   ▪️ Change vs Last Week: {change:+.2f}% → {trend}")
else:
    print(f"⚠️ No historical data found for market '{market_input}'")

print("="*55)

# ================================================================
# 12️⃣ Visual output
# ================================================================
if not hist_df.empty:
    plt.figure(figsize=(10,5))
    plt.plot(hist_df['Price_Date'], hist_df['Modal_Price'], marker='o', label='Historical Prices')
    plt.axhline(pred_price, color='r', linestyle='--', label=f'Predicted Price ₹{pred_price:.0f}')
    plt.title(f'Historical & Predicted {commodity_input.capitalize()} Prices - {market_input}')
    plt.xlabel('Date')
    plt.ylabel('Modal Price (₹)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
