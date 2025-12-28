import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("air_quality.csv")

# Features and target
X = data[['Temperature', 'Humidity', 'Wind Speed', 'Pressure',
          'Cloud Cover', 'Latitude', 'Longitude']]
y = data['PM2.5']

# Handle missing values
X = X.fillna(X.mean())
y = y.fillna(y.mean())

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "pm25_model.pkl")

print("Model trained and saved successfully")
