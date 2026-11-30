import pandas as pd
from sklearn.preprocessing import StandardScaler
# Dataset'i oku
df = pd.read_csv("data/marketing_campaign.csv", sep="\t")

print("Başlangıç veri boyutu:", df.shape)

# Eksik Income değerlerini kontrol et
print("\nEksik Income:")
print(df["Income"].isnull().sum())

# Doğum yılı değerlerini kontrol et
print("\nEn eski doğum yılı:", df["Year_Birth"].min())
print("En yeni doğum yılı:", df["Year_Birth"].max())

# Gelir istatistikleri
print("\nIncome istatistikleri:")
print(df["Income"].describe())
print("\n1893 doğum yılı ve çevresindeki kayıtlar:")
print(df[df["Year_Birth"] < 1940][["ID", "Year_Birth", "Income"]].sort_values("Year_Birth"))

print("\n600000 üzeri gelirler:")
print(df[df["Income"] > 100000][["ID", "Year_Birth", "Income"]].sort_values("Income"))
# -------------------------
# VERİ TEMİZLEME
# -------------------------

# 1. Anormal doğum yıllarını kaldır
df = df[df["Year_Birth"] >= 1940].copy()

# 2. Aşırı Income uç değerini kaldır
df = df[df["Income"] < 600000].copy()

# 3. Eksik Income değerlerini medyan ile doldur
income_median = df["Income"].median()
df["Income"] = df["Income"].fillna(income_median)

print("\nIncome için kullanılan medyan:")
print(income_median)

print("\nTemizleme sonrası veri boyutu:")
print(df.shape)

print("\nEksik değer sayısı:")
print(df.isnull().sum().sum())

print("\nYeni doğum yılı aralığı:")
print(df["Year_Birth"].min(), "-", df["Year_Birth"].max())

print("\nYeni Income aralığı:")
print(df["Income"].min(), "-", df["Income"].max())

# K-Means için kullanılacak özellikler
features = [
    "Income",
    "Recency",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "NumDealsPurchases",
    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumWebVisitsMonth"
]

X = df[features]

print("\nK-Means için seçilen özellikler:")
print(X.columns.tolist())

print("\nModel verisinin boyutu:")
print(X.shape)
# Verileri ölçeklendirme
scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\nÖlçeklendirme tamamlandı!")

print("Ölçeklendirilmiş veri boyutu:")
print(X_scaled.shape)

print("\nİlk 5 müşterinin ölçeklendirilmiş verileri:")
print(X_scaled[:5])