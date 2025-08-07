import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

data = {
    'domain': ['google.com', 'facebook.com', 'd9f8s7df9.com', 'badflux1.com', 'phishy.biz'],
    'unique_ips': [3, 2, 50, 120, 30],
    'ttl_avg': [300, 250, 60, 30, 45],
    'entropy': [2.1, 2.3, 4.8, 5.2, 4.7],
    'length': [10, 12, 13, 11, 10],
    'label': [0, 0, 1, 1, 1]
}

df = pd.DataFrame(data)
X = df[['unique_ips', 'ttl_avg', 'entropy', 'length']]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

print("📊 Model Evaluation:")
print(classification_report(y_test, model.predict(X_test)))

# Save model to correct path
output_path = os.path.join(os.path.dirname(__file__), '../model/domain_detector.pkl')
joblib.dump(model, output_path)
print(f"✅ Model saved to '{output_path}'")
