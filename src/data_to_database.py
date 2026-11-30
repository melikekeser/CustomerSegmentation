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

# Verileri mevcut tabloya aktar
df.to_sql(
    "customers",
    engine,
    if_exists="append",
    index=False
)

print("Müşteri verileri PostgreSQL'e aktarıldı!")
print("Aktarılan müşteri sayısı:", len(df))

engine.dispose()