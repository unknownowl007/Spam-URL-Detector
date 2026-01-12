import pandas as pd
import re

# YOUR STARTER CODE
def extract_features(url):
    return [
        len(url),
        url.count('.'),
        url.count('-'),
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        1 if url.startswith('https') else 0,
        1 if any(word in url.lower() for word in ['login', 'verify', 'bank']) else 0
    ]

# --- APPLYING TO TRAINING DATA ---
print("Extracting features from Training data...")
df_train = pd.read_csv("datasets/cleaned_train.csv")

# Apply the function to the 'url' column
X_train = df_train['url'].apply(extract_features).tolist()

# Convert to a clean DataFrame
feature_names = ['url_len', 'dots', 'hyphens', 'is_ip', 'has_https', 'bad_words']
train_features = pd.DataFrame(X_train, columns=feature_names)
train_features['label'] = df_train['label'].values

# Save
train_features.to_csv("datasets/features_train.csv", index=False)
print("Saved features_train.csv")


# --- APPLYING TO TESTING DATA ---
print("Extracting features from Testing data...")
df_test = pd.read_csv("datasets/cleaned_test.csv")

X_test = df_test['url'].apply(extract_features).tolist()

test_features = pd.DataFrame(X_test, columns=feature_names)
test_features['label'] = df_test['label'].values

# Save
test_features.to_csv("datasets/features_test.csv", index=False)
print("Saved features_test.csv")