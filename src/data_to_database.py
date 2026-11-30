import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass

# CSV dosyasını oku
df = pd.read_csv("data/marketing_campaign.csv", sep="\t")

# Sütun isimlerini PostgreSQL tablosuyla eşleştir
df.columns = df.columns.str.lower()

# Tarih sütununu düzenle
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"], dayfirst=True, errors="coerce"
).dt.date

# PostgreSQL bağlantısı
password = getpass("PostgreSQL şifrenizi girin: ")

connection_url = URL.create(
    "postgresql+psycopg2",
    username="melike",
    password=password,
    host="localhost",
    port=5432,
    database="customer_segmentation"
)

engine = create_engine(connection_url)

try:
    # Mevcut müşterileri kontrol et
    with engine.connect() as connection:
        result = connection.exec_driver_sql(
            "SELECT COUNT(*) FROM customers"
        )
        existing_count = result.scalar()

    if existing_count > 0:
        print(f"Veritabanında zaten {existing_count} müşteri var.")
        print("Tekrar veri aktarımı yapılmadı.")

    else:
        # Müşterileri veritabanına aktar
        df.to_sql(
            "customers",
            engine,
            if_exists="append",
            index=False
        )

        print("Müşteri verileri PostgreSQL'e aktarıldı!")
        print("Aktarılan müşteri sayısı:", len(df))

finally:
    engine.dispose()