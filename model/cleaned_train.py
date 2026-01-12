import pandas as pd

# 1. Load the file
df = pd.read_csv("datasets/Training.csv")

# 2. Drop empty rows
df = df.dropna()

# 3. Convert labels in the 'status' column
# Mapping 'phishing' to 1 and 'legitimate' to 0
df['status'] = df['status'].map({
    'phishing': 1,
    'legitimate': 0
})

# 4. Rename 'status' to 'label' so our model code stays simple later
df = df.rename(columns={'status': 'label'})

# 5. Save the file
df.to_csv("datasets/cleaned_train.csv", index=False)

print("Training data cleaning complete. File saved as cleaned_train.csv")