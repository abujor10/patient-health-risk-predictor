# train_model.py
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier

#  Dummy Clinical Data: [Age, Blood Pressure]
X_train = np.array([[25, 80], [60, 140], [30, 85], [70, 130], [20, 75], [80, 150]])
y_train = np.array([0, 1, 0, 1, 0, 1]) # 0 = Low Risk, 1 = High Risk

# Initialize and Train the Model
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X_train, y_train)

# (Saved) the trained model to a file
joblib.dump(model, 'model.pkl')

print("--- Serialization Complete ---")
print("Model successfully saved as 'model.pkl'!")