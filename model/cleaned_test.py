import pandas as pd

# 1. Load the file
df = pd.read_csv("datasets/Testing.csv")

# 2. Drop empty rows
df = df.dropna()

# 3. Convert labels in the 'status' column
df['status'] = df['status'].map({
    'phishing': 1,
    'legitimate': 0
})

# 4. Rename 'status' to 'label'
df = df.rename(columns={'status': 'label'})

# 5. Save the file
df.to_csv("datasets/cleaned_test.csv", index=False)

print("Testing data cleaning complete. File saved as cleaned_test.csv")