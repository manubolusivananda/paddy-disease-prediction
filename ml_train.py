"""
Train a tiny model on synthetic data (7 agronomic features -> 4 classes).
Replace this with real, labeled field data when available.
"""

from pathlib import Path
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from joblib import dump

# Set seed for reproducibility
np.random.seed(42)

# Number of samples
N = 1200

# Features: temp, humidity, rainfall, leaf_wetness, N, P, K
X = np.column_stack([
    np.random.uniform(18, 38, N),   # temperature (°C)
    np.random.uniform(40, 98, N),   # humidity (%)
    np.random.uniform(0, 300, N),   # rainfall (mm/month)
    np.random.uniform(0, 1, N),     # leaf wetness index
    np.random.uniform(10, 140, N),  # Nitrogen
    np.random.uniform(5, 80, N),    # Phosphorus
    np.random.uniform(20, 160, N),  # Potassium
])

# Synthetic labeling heuristics (for demo only!)
labels = []
for t, h, r, w, n, p, k in X:
    if w > 0.7 and h > 85 and r > 120:
        labels.append("Blast")
    elif h > 80 and r > 80 and t > 28:
        labels.append("Bacterial Blight")
    elif (n < 40 or p < 15) and r < 120:
        labels.append("Brown Spot")
    else:
        labels.append("Healthy")

labels = np.array(labels)

# Define pipeline (scaler + random forest)
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("rf", RandomForestClassifier(n_estimators=200, random_state=42)),
])

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.2, random_state=42, stratify=labels
)

# Train
pipe.fit(X_train, y_train)

# Evaluate
print(classification_report(y_test, pipe.predict(X_test)))

# Save artifacts
artifacts = Path(__file__).parent / "artifacts"
artifacts.mkdir(exist_ok=True)

# Persist the whole pipeline (scaler + model)
dump(pipe, artifacts / "model.pkl")
print("✅ Saved artifacts/model.pkl")

