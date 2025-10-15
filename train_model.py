import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Path to CSV file
CSV_PATH = os.path.join(os.path.dirname(__file__), "Crop_recommendation.csv")

# Load dataset
data = pd.read_csv(CSV_PATH)

# Features and labels
X = data[['N','P','K','temperature','humidity','ph','rainfall']]
y = data['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest Classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
accuracy = model.score(X_test, y_test)
print(f"Model accuracy: {accuracy*100:.2f}%")

# Save the model as pickle
MODEL_PATH = os.path.join(os.path.dirname(__file__), "crop_model.pkl")
pickle.dump(model, open(MODEL_PATH, "wb"))
print(f"Model saved at {MODEL_PATH}")
