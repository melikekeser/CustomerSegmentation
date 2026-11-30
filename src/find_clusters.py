import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Proje klasörünün yolunu belirle
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Veri setini oku
df = pd.read_csv(DATA_DIR / "marketing_campaign.csv", sep="\t")

print("Başlangıç veri boyutu:", df.shape)

# Veri temizleme
df = df.dropna(subset=["Income"])
df = df[df["Year_Birth"] >= 1940]
df = df[df["Income"] < 600000].copy()

print("Temizleme sonrası veri boyutu:", df.shape)

# K-Means özellikleri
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

# Ölçeklendirme
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Ölçeklendirme tamamlandı!")

# Elbow yöntemi
inertia_values = []

for k in range(1, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)
    inertia_values.append(model.inertia_)

# Elbow grafiği
plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), inertia_values, marker="o")
plt.xlabel("Küme Sayısı")
plt.ylabel("Inertia")
plt.title("Elbow Yöntemi")
plt.xticks(range(1, 11))
plt.grid(True)
plt.show()

# K-Means modeli: 3 segment
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Segment"] = kmeans.fit_predict(X_scaled)

# Segmentlerdeki müşteri sayıları
print("\nMÜŞTERİ SEGMENTLERİ")
print(df["Segment"].value_counts().sort_index())

# Segmentlerin ortalama özellikleri
print("\nSEGMENTLERİN ORTALAMA ÖZELLİKLERİ")
print(df.groupby("Segment")[features].mean().round(2))

# Segment isimleri
segment_names = {
    0: "Orta Harcamalı Müşteriler",
    1: "Düşük Harcamalı Müşteriler",
    2: "Premium Müşteriler"
}

df["Segment_Name"] = df["Segment"].map(segment_names)

# Segment sonuçlarını CSV olarak kaydet
output_path = DATA_DIR / "customer_segments.csv"
df.to_csv(output_path, index=False)

print("\nSEGMENT İSİMLERİ VE MÜŞTERİ SAYILARI")
print(df["Segment_Name"].value_counts())

print("\nSegment sonuçları kaydedildi!")
print("Dosya konumu:", output_path)