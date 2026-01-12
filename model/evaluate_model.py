import pandas as pd
import joblib
import re
from sklearn.metrics import confusion_matrix, classification_report

# 1. LOAD THE SAVED MODEL AND TEST DATA
print("Loading model and test dataset...")
model = joblib.load("model/phishing_model.pkl")
df_test = pd.read_csv("datasets/cleaned_test.csv")

# 2. THE SAME 10 FEATURES THAT GAVE US 81%
def extract_features(url):
    url = str(url).lower()
    brands = ['google', 'facebook', 'microsoft', 'amazon', 'apple', 'netflix', 'instagram']
    return [
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('/'),
        1 if "//" in url[7:] else 0,
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        1 if url.startswith('https') else 0,
        sum(c.isdigit() for c in url) / len(url) if len(url) > 0 else 0,
        1 if any(word in url for word in ['login', 'verify', 'bank', 'secure', 'update']) else 0,
        1 if any(brand in url for brand in brands) else 0
    ]

# 3. PROCESS THE DATA
print("Extracting features from test set...")
X_test = df_test['url'].apply(extract_features).tolist()
y_test = df_test['label']

# 4. GENERATE PREDICTIONS
y_pred = model.predict(X_test)

# 5. OUTPUT RESULTS
print("\n" + "="*30)
print("   MODEL EVALUATION REPORT")
print("="*30)

print("\n--- CONFUSION MATRIX ---")
cm = confusion_matrix(y_test, y_pred)
print(cm)

print("\n--- DETAILED METRICS ---")
print(classification_report(y_test, y_pred, target_names=['Legitimate', 'Phishing']))

# 6. EXPLAINING THE MATRIX
print("\n--- QUICK INTERPRETATION ---")
print(f"True Negatives (Safe sites correctly caught): {cm[0][0]}")
print(f"False Positives (Safe sites wrongly flagged): {cm[0][1]}")
print(f"False Negatives (Scams missed by model):     {cm[1][0]}")
print(f"True Positives (Scams correctly caught):     {cm[1][1]}")