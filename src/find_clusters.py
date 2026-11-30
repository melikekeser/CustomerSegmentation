import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Veri setini oku
df = pd.read_csv("data/marketing_campaign.csv", sep="\t")

# Veri temizleme
df = df.dropna(subset=["Income"])
df = df[df["Year_Birth"] >= 1940]
df = df[df["Income"] < 600000]
df["Income"] = df["Income"].fillna(df["Income"].median())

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

# Elbow yöntemi
inertia_values = []

for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inertia_values.append(kmeans.inertia_)

# Grafiği çiz
plt.plot(range(1, 11), inertia_values, marker="o")
plt.xlabel("Küme Sayısı")
plt.ylabel("Inertia")
plt.title("Elbow Yöntemi")
plt.show()
# K-Means modelini oluşturma
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

# Modeli eğitme ve müşterileri gruplandırma
df["Segment"] = kmeans.fit_predict(X_scaled)

# Segmentlerdeki müşteri sayıları
print("\nMüşteri segmentleri:")
print(df["Segment"].value_counts().sort_index())

# Segmentlerin ortalama özellikleri
print("\nSegmentlerin ortalama özellikleri:")
print(df.groupby("Segment")[features].mean().round(2))
# Segmentlere açıklayıcı isimler verme
segment_names = {
    0: "Orta Harcamalı Müşteriler",
    1: "düşük  Harcamalı Müşteriler",
    2: "Premium Müşteriler",
    3: "Yüksek Harcamalı Müşteriler"
}

df["Segment_Name"] = df["Segment"].map(segment_names)

# Segment sonuçlarını CSV olarak kaydetme
df.to_csv("data/customer_segments.csv", index=False)

print("\nSegment isimleri ve müşteri sayıları:")
print(df["Segment_Name"].value_counts())

print("\nSegment sonuçları kaydedildi!")