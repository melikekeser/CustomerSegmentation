import pandas as pd

file_path = "data/marketing_campaign.csv"

df = pd.read_csv(file_path, sep="\t")

print("Satır ve sütun sayısı:")
print(df.shape)

print("\nSütunlar:")
print(df.columns.tolist())

print("\nİlk 5 müşteri:")
print(df.head())

print("\nVeri bilgileri:")
df.info()

print("\nEksik değerler:")
print(df.isnull().sum())