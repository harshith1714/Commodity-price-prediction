import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
import os

warnings.filterwarnings("ignore")

# ================================
# Page config and styling for uniqueness
# ================================
st.set_page_config(page_title="🌾 Enhanced Commodity Price Predictor", layout="wide")

page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1560493676-04071c5f467b?auto=format&fit=crop&w=1350&q=80");
    /* Image shows a farm field with crops, lightly related to agriculture commodities */
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #1b262c;
}
.block-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 15px;
    padding: 2rem 3rem;
    max-width: 900px;
    margin: auto;
    box-shadow: 3px 3px 15px 2px rgba(0, 0, 0, 0.1);
    font-family: 'Roboto', sans-serif;
}
h1, h2, h3, h4 {
    font-weight: 800;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)


# ================================
# Commodity mapping and data loader with caching
# ================================
commodity_files = {
    'Rice': 'rice.csv',
    'Wheat': 'wheat.csv',
    'Onion': 'onion.csv',
    'Potato': 'potato.csv',
    'Tomato': 'tomato.csv'
}

@st.cache_data
def load_data(file):
    df_local = pd.read_csv(file)
    df_local.columns = df_local.columns.str.strip()
    df_local['Price_Date'] = pd.to_datetime(df_local['Price_Date'], errors='coerce')
    df_local.dropna(subset=['Price_Date', 'Modal_Price'], inplace=True)
    df_local['Market Name'] = df_local['Market Name'].astype(str).str.strip()
    df_local['District Name'] = df_local['District Name'].astype(str).str.strip()
    df_local['Commodity'] = df_local['Commodity'].astype(str).str.strip()
    return df_local

st.title("🌾 Multi-Commodity Price Predictor")
st.markdown("Predict commodity modal prices with interactive insights and historical analytics.")

commodity_input = st.selectbox(
    "Select Commodity",
    list(commodity_files.keys()),
    index=0,
    help="Choose the commodity for price prediction."
)
file_name = commodity_files[commodity_input]

if not os.path.exists(file_name):
    st.error(f"Required dataset '{file_name}' is missing. Please add the file to proceed.")
    st.stop()

df = load_data(file_name)

# ================================
# Feature engineering for date-time & encoding
# ================================
df['Year'] = df['Price_Date'].dt.year
df['Month'] = df['Price_Date'].dt.month
df['Day'] = df['Price_Date'].dt.day
df['WeekOfYear'] = df['Price_Date'].dt.isocalendar().week

df_enc = pd.get_dummies(df, columns=['Market Name', 'District Name', 'Commodity'], drop_first=True)

drop_cols = ['STATE', 'Price_Date', 'Modal_Price'] if 'STATE' in df_enc.columns else ['Price_Date', 'Modal_Price']
feature_cols = [col for col in df_enc.columns if col not in drop_cols]

X = df_enc[feature_cols]
y = df_enc['Modal_Price']

# ================================
# Train/test split and model training
# ================================
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=True)
model = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

# ================================
# UI: Display model performance clearly
# ================================
st.markdown("### 📊 Model Performance Metrics")
perf_col1, perf_col2, perf_col3 = st.columns(3)
perf_col1.metric("MAE", f"{mae:.2f}", "Lower is better")
perf_col2.metric("RMSE", f"{rmse:.2f}", "Lower is better")
perf_col3.metric("R² Score", f"{r2:.3f}", "Higher is better")

# ================================
# Market list derivation
# ================================
market_cols = [col for col in feature_cols if col.startswith('Market Name_')]
market_list = [col.replace('Market Name_', '') for col in market_cols]
market_list.sort()

# ================================
# Input selection for prediction
# ================================
st.markdown("### 🔮 Predict Modal Price")
market_input = st.selectbox("Choose Market", market_list, help="Select the market for prediction.")
date_input = st.date_input("Select Date for Prediction", help="Select a future or current date.")

# ================================
# Prediction code on button click
# ================================
if st.button("Predict Price"):
    input_sample = {col: 0 for col in feature_cols}
    input_sample['Year'] = date_input.year
    input_sample['Month'] = date_input.month
    input_sample['Day'] = date_input.day
    input_sample['WeekOfYear'] = date_input.isocalendar().week

    # Activate relevant market & commodity dummies
    market_col_name = f"Market Name_{market_input}"
    commodity_col_name = f"Commodity_{commodity_input}"
    if market_col_name in feature_cols:
        input_sample[market_col_name] = 1
    if commodity_col_name in feature_cols:
        input_sample[commodity_col_name] = 1

    X_pred = pd.DataFrame([input_sample])[feature_cols]
    pred_price = model.predict(X_pred)[0]

    st.success(f"💰 Predicted modal price for {commodity_input} at {market_input} on {date_input}: ₹{pred_price:.2f}")

    # ================================
    # Historical data for selected market
    # ================================
    hist_data = df[df['Market Name'].str.lower() == market_input.lower()]

    if not hist_data.empty:
        st.markdown("### 📈 Historical Price Data & Insights")
        min_price = hist_data['Modal_Price'].min()
        max_price = hist_data['Modal_Price'].max()
        avg_price = hist_data['Modal_Price'].mean()
        last_week_avg = hist_data.tail(7)['Modal_Price'].mean()
        perc_change = ((pred_price - last_week_avg) / last_week_avg) * 100
        trend = "📈 Increasing" if perc_change > 0 else "📉 Decreasing"

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Min Price", f"₹{min_price:.2f}")
        col2.metric("Max Price", f"₹{max_price:.2f}")
        col3.metric("Avg Price", f"₹{avg_price:.2f}")
        col4.metric("Change vs Last 7 days", f"{perc_change:+.2f}%", delta=trend)

        # Plot historical + predicted prices with Matplotlib
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(hist_data['Price_Date'], hist_data['Modal_Price'], 'o-', label="Historical Prices", color="#007ACC")
        ax.axhline(pred_price, color="#E74C3C", linestyle='--', label=f"Predicted Price ₹{pred_price:.0f}")
        ax.set_title(f"{commodity_input} Prices at {market_input}", fontsize=14, fontweight='bold')
        ax.set_xlabel("Date")
        ax.set_ylabel("Modal Price (₹)")
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()

        st.pyplot(fig)
    else:
        st.warning(f"No historical price data found for market '{market_input}'.")

else:
    st.info("👇 Select market and prediction date, then click 'Predict Price'.")

# ================================
# Additional enhancements:
# ================================
st.markdown("""
### ℹ️ About This App
- Uses Random Forest Regression trained on historical modal prices.
- Encodes markets, districts, and commodities with one-hot encoding.
- Provides interactive price predictions on selected date and market.
- Visualizes historical prices alongside the predicted price.
- Displays statistical insights: min, max, average, and recent trends.
- Responsive layout with modern design touches for better user experience.
""")
