import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

# PostgreSQL bağlantısı
password = getpass("PostgreSQL şifrenizi girin: ")

url = URL.create(
    "postgresql+psycopg2",
    username="melike",
    password=password,
    host="localhost",
    port=5432,
    database="customer_segmentation"
)

engine = create_engine(url)

try:
    # Verileri doğrudan veritabanından çek
    df = pd.read_sql("SELECT * FROM customers", engine)

    print("Veritabanından çekilen veri:", df.shape)

    # Veri temizleme
    df = df.dropna(subset=["income"])
    df = df[df["year_birth"] >= 1940]
    df = df[df["income"] < 600000].copy()

    print("Temizleme sonrası veri:", df.shape)

    # K-Means özellikleri
    features = [
        "income",
        "recency",
        "mntfruits",
        "mntmeatproducts",
        "mntfishproducts",
        "mntsweetproducts",
        "numdealspurchases",
        "numwebpurchases",
        "numcatalogpurchases",
        "numstorepurchases",
        "numwebvisitsmonth"
    ]

    X = df[features]

    # Ölçeklendirme
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    print("\nÖlçeklendirme tamamlandı!")

    # K-Means modeli
    kmeans = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["segment"] = kmeans.fit_predict(X_scaled)

    # Segment sonuçları
    print("\nMÜŞTERİ SEGMENTLERİ")
    print(df["segment"].value_counts().sort_index())

    # Segment ortalamaları
    print("\nSEGMENTLERİN ORTALAMA ÖZELLİKLERİ")
    print(df.groupby("segment")[features].mean().round(2))

    # Model performans değerlendirmesi
    silhouette = silhouette_score(X_scaled, df["segment"])
    davies_bouldin = davies_bouldin_score(X_scaled, df["segment"])
    calinski = calinski_harabasz_score(X_scaled, df["segment"])

    print("\nMODEL PERFORMANS DEĞERLENDİRMESİ")
    print("Silhouette Score:", round(silhouette, 4))
    print("Davies-Bouldin Score:", round(davies_bouldin, 4))
    print("Calinski-Harabasz Score:", round(calinski, 2))

    # Farklı küme sayılarını karşılaştırma
    print("\nKÜME SAYISI KARŞILAŞTIRMASI")

    for k in range(3, 7):
        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = model.fit_predict(X_scaled)
        score = silhouette_score(X_scaled, labels)

        print(f"{k} küme için Silhouette Score: {score:.4f}")

    # Segment sonuçlarını PostgreSQL'e kaydet
    df[["id", "segment"]].to_sql(
        "customer_segments",
        engine,
        if_exists="replace",
        index=False
    )

    print("\nSegment sonuçları PostgreSQL'e kaydedildi!")

finally:
    engine.dispose()

print("\nMODELLEME İŞLEMİ TAMAMLANDI!")