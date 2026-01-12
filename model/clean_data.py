import pandas as pd

# --- CLEAN TRAINING DATA ---
df_train = pd.read_csv("datasets/Training.csv")
df_train = df_train.dropna()

# Convert labels to numbers
df_train['label'] = df_train['label'].map({'phishing': 1, 'legitimate': 0 , 'bad': 1, 'good': 0, '1':1, '0':0})

# Save it
df_train.to_csv("datasets/cleaned_train.csv", index=False)
print("Training data cleaned!")


# --- CLEAN TESTING DATA ---
df_test = pd.read_csv("datasets/Testing.csv")
df_test = df_test.dropna()

# Convert labels to numbers
df_test['label'] = df_test['label'].map({'phishing': 1, 'legitimate': 0 ,'bad': 1, 'good': 0, '1':1, '0':0})

# Save it
df_test.to_csv("datasets/cleaned_test.csv", index=False)
print("Testing data cleaned!")