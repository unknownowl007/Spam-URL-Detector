import pandas as pd
df_train=pd.read_csv("datasets/Training.csv")
print(df_train.head())
print(df_train.columns)
print(df_train.shape)

df_test=pd.read_csv("datasets/Testing.csv")
print(df_train.head())
print(df_train.columns)
print(df_train.shape)
