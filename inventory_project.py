import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# --- 1. DATA GENERATION ---
np.random.seed(42)
days = 730
date_list = [datetime(2024, 1, 1) + timedelta(days=x) for x in range(days)]
base_sales = np.linspace(50, 90, days)
seasonality = 15 * np.sin(2 * np.pi * np.array(range(days)) / 365)
noise = np.random.normal(0, 5, days)
units_sold = np.maximum(0, (base_sales + seasonality + noise).astype(int))

df = pd.DataFrame({
    'Day_Number': np.arange(days),       # Numerical day for regression
    'Units_Sold': units_sold,
    'Is_Promotion': np.random.choice([0, 1], size=days, p=[0.8, 0.2])
})

# --- 2. DATA VISUALIZATION ---
plt.figure(figsize=(12, 6))
plt.plot(date_list, df['Units_Sold'], color='teal', label='Actual Sales')
plt.title('2-Year Historical Inventory Demand')
plt.xlabel('Date')
plt.ylabel('Units Sold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('demand_trend.png')   # Save before show to avoid blank image
plt.show()

# --- 3. THE AI MODEL (Linear Regression) ---
X = df[['Day_Number', 'Is_Promotion']]  # Features
y = df['Units_Sold']                    # Target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# --- 4. RESULTS ---
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print(f"Model Training Complete.")
print(f"Mean Absolute Error: {mae:.2f} units")
print(f"Accuracy (R2 Score): {r2:.2f}")

# Predict for the next 7 days
future_dates = pd.DataFrame({
    'Day_Number': np.arange(days, days + 7),
    'Is_Promotion': [0] * 7
})
future_preds = model.predict(future_dates)
print("\nForecast for Next 7 Days:", future_preds.astype(int))
