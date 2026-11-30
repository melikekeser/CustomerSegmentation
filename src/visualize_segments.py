import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine, URL
from getpass import getpass
from pathlib import Path

# Proje klasörünün yolunu belirle
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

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
    # Müşteri verilerini ve segmentlerini birleştir
    query = """
    SELECT
        c.id,
        c.income,
        c.mntfruits,
        c.mntmeatproducts,
        c.mntfishproducts,
        c.mntsweetproducts,
        s.segment
    FROM customers c
    JOIN customer_segments s ON c.id = s.id
    WHERE c.income IS NOT NULL
      AND c.year_birth >= 1940
      AND c.income < 600000
    """

    df = pd.read_sql(query, engine)

    print("Grafikler için çekilen veri:", df.shape)

    # Segment isimleri
    segment_names = {
        0: "Orta Harcamalı",
        1: "Düşük Harcamalı",
        2: "Premium"
    }

    # 1. Grafik: Müşteri segmentlerinin dağılımı
    segment_counts = df["segment"].value_counts().sort_index()

    plt.figure(figsize=(7, 7))
    plt.pie(
        segment_counts,
        labels=[segment_names[i] for i in segment_counts.index],
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Müşteri Segmentlerinin Dağılımı")
    plt.savefig(DATA_DIR / "segment_distribution.png", bbox_inches="tight")
    plt.show()
    plt.close()

    # 2. Grafik: Segmentlere göre ortalama gelir
    income_means = df.groupby("segment")["income"].mean()

    plt.figure(figsize=(8, 5))
    income_means.plot(kind="bar")
    plt.title("Segmentlere Göre Ortalama Gelir")
    plt.xlabel("Müşteri Segmenti")
    plt.ylabel("Ortalama Gelir")
    plt.xticks(
        ticks=range(len(income_means)),
        labels=[segment_names[i] for i in income_means.index],
        rotation=0
    )
    plt.tight_layout()
    plt.savefig(DATA_DIR / "segment_income.png", bbox_inches="tight")
    plt.show()
    plt.close()

    # 3. Grafik: Segmentlere göre ürün harcamaları
    product_columns = [
        "mntfruits",
        "mntmeatproducts",
        "mntfishproducts",
        "mntsweetproducts"
    ]

    product_means = df.groupby("segment")[product_columns].mean()

    product_means.index = [
        segment_names[i] for i in product_means.index
    ]

    product_means.columns = ["Meyve", "Et", "Balık", "Tatlı"]

    product_means.plot(kind="bar", figsize=(10, 6))
    plt.title("Segmentlere Göre Ortalama Ürün Harcamaları")
    plt.xlabel("Müşteri Segmenti")
    plt.ylabel("Ortalama Harcama")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(DATA_DIR / "segment_products.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("\nGrafikler başarıyla oluşturuldu!")
    print("Grafiklerin kaydedildiği klasör:", DATA_DIR)

finally:
    engine.dispose()
