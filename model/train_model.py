import pandas as pd
import re
from sklearn.ensemble import RandomForestClassifier  # Changed this
from sklearn.metrics import accuracy_score
import joblib

# 1. THE FEATURE EXTRACTION FUNCTION
def extract_features(url):
    url = str(url).lower()
    brands = ['google', 'facebook', 'microsoft', 'amazon', 'apple', 'netflix', 'instagram', 'paypal', 'ebay', 'walmart', 'outlook']
    
    # New: Count subdomains (dots before the main domain)
    dots = url.count('.')
    subdomains = dots - 1 if dots > 1 else 0
    
    return [
        len(url),                         # 1
        dots,                             # 2
        url.count('-'),                   # 3
        url.count('/'),                   # 4
        url.count('@'),                   # 5
        url.count('?'),                   # 6
        url.count('_') + url.count('%'),  # 7. New: Special chars
        subdomains,                       # 8. New: Subdomain count
        1 if "//" in url[7:] else 0,      # 9
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0, # 10
        1 if url.startswith('https') else 0, # 11
        sum(c.isdigit() for c in url) / len(url) if len(url) > 0 else 0, # 12
        1 if any(word in url for word in ['login', 'verify', 'bank', 'secure', 'update', 'support', 'service']) else 0, # 13
        1 if any(brand in url for brand in brands) else 0, # 14
        1 if any(url.endswith(ext) for ext in ['.php', '.html', '.aspx', '.exe']) else 0 # 15. New: File extension
    ]

# 2. LOAD DATASETS
print("Loading cleaned data...")
df_train = pd.read_csv("datasets/cleaned_train.csv")
df_test = pd.read_csv("datasets/cleaned_test.csv")

# 3. APPLY TO DATASET
X_train = df_train['url'].apply(extract_features).tolist()
y_train = df_train['label']
X_test = df_test['url'].apply(extract_features).tolist()
y_test = df_test['label']

# 4. TRAIN THE MODEL (Tuned Random Forest)
print("Training Tuned Random Forest Engine...")
model = RandomForestClassifier(
    n_estimators=300, 
    max_depth=30, 
    min_samples_split=2, 
    class_weight='balanced', 
    random_state=42
)
model.fit(X_train, y_train)

# 5. EVALUATE
predictions = model.predict(X_test)
new_accuracy = accuracy_score(y_test, predictions)
print(f"\n==============================")
print(f"ACCURACY: {new_accuracy * 100:.2f}%")
print(f"==============================")

# 6. SAVE THE BRAIN
joblib.dump(model, "model/phishing_model.pkl")
print("New model saved as model/phishing_model.pkl")