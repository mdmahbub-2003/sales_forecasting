import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import pickle

# Dummy training data
np.random.seed(42)
df = pd.DataFrame({
    "Product": np.random.choice(["A", "B", "C"], 100),
    "MarketingSpend": np.random.randint(1000, 50000, 100),
    "CloudInfraCost": np.random.randint(500, 20000, 100),
})
df["Sales"] = (
    df["MarketingSpend"] * 0.3 +
    df["CloudInfraCost"] * 0.4 +
    np.random.randint(1000, 5000, 100)
)

# Encode product
encoder = LabelEncoder()
df["Product"] = encoder.fit_transform(df["Product"])

# Train model
X = df[["Product", "MarketingSpend", "CloudInfraCost"]]
y = df["Sales"]
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model + encoder
with open("model.pkl", "wb") as f:
    pickle.dump((model, encoder), f)

print("Model trained & saved successfully!")
