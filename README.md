# Customer Segmentation Project

## Proje Hakkında

Bu proje, müşteri davranışlarını ve harcama alışkanlıklarını analiz ederek müşterileri benzer özelliklerine göre gruplandırmayı amaçlamaktadır.

Proje kapsamında **Python, PostgreSQL ve K-Means kümeleme algoritması** kullanılarak müşteri segmentasyonu gerçekleştirilmiştir.

Amaç, müşterilerin gelirlerini, alışveriş davranışlarını ve ürün harcamalarını inceleyerek işletmelerin daha etkili pazarlama stratejileri geliştirmesine yardımcı olabilecek müşteri grupları oluşturmaktır.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- SQL
- Pandas
- Scikit-learn
- Matplotlib
- Git & GitHub

## Proje Yapısı

```text
CustomerSegmentation/
│
├── data/
│   ├── marketing_campaign.csv
│   ├── customer_segments.csv
│   ├── segment_distribution.png
│   ├── segment_income.png
│   └── segment_products.png
│
├── src/
│   ├── check_dataset.py
│   ├── data_cleaning.py
│   ├── data_to_database.py
│   ├── find_clusters.py
│   ├── model_from_database.py
│   └── visualize_segments.py
│
└── .gitignore
```

## Proje Aşamaları

### 1. Veri Setinin İncelenmesi
Müşteri verileri incelenmiş, eksik değerler ve aykırı değerler tespit edilmiştir.

### 2. Veri Temizleme
- Eksik gelir değerlerine sahip kayıtlar çıkarılmıştır.
- Gerçekçi olmayan doğum yılları filtrelenmiştir.
- Aykırı gelir değerleri temizlenmiştir.
- Analiz için uygun veri seti hazırlanmıştır.

Temizleme sonucunda 2240 müşteri kaydından 2212 kayıt elde edilmiştir.

### 3. PostgreSQL Entegrasyonu
Veriler PostgreSQL veritabanına aktarılmıştır.

Veritabanında müşteri bilgileri ve oluşturulan segment sonuçları ayrı tablolarda tutulmuştur.

### 4. K-Means Kümeleme
Müşterileri benzer özelliklerine göre gruplandırmak için K-Means algoritması kullanılmıştır.

Model öncesinde StandardScaler ile özellikler ölçeklendirilmiştir.

Farklı küme sayıları denenmiş ve değerlendirme metrikleri karşılaştırılmıştır.

En uygun küme sayısı 3 olarak belirlenmiştir.

### 5. Model Değerlendirme

Model performansı aşağıdaki metriklerle değerlendirilmiştir:

| Değerlendirme Metriği | Sonuç |
|---|---:|
| Silhouette Score | 0.2664 |
| Davies-Bouldin Score | 1.5173 |
| Calinski-Harabasz Score | 913.9 |

### 6. Müşteri Segmentleri

Model sonucunda müşteriler üç gruba ayrılmıştır:

| Segment | Müşteri Sayısı | Oran | Açıklama |
|---|---:|---:|---|
| Segment 0 | 622 | %28.1 | Orta Harcamalı Müşteriler |
| Segment 1 | 990 | %44.8 | Düşük Harcamalı Müşteriler |
| Segment 2 | 600 | %27.1 | Premium Müşteriler |

### 7. Görselleştirme

Segment sonuçları aşağıdaki grafiklerle görselleştirilmiştir:

**Segment Dağılımı**

![Segment Distribution](data/segment_distribution.png)

**Segmentlere Göre Ortalama Gelir**

![Segment Income](data/segment_income.png)

**Segmentlere Göre Ürün Harcamaları**

![Segment Products](data/segment_products.png)

## Kurulum ve Çalıştırma

### Gereksinimler

- Python
- PostgreSQL
- Gerekli Python kütüphaneleri
- PostgreSQL bağlantı bilgileri

Python kütüphanelerini yüklemek için:

```bash
pip install pandas numpy scikit-learn sqlalchemy psycopg2-binary matplotlib
```

### Çalıştırma Sırası

Proje ana klasöründe terminal açılarak aşağıdaki komutlar sırasıyla çalıştırılabilir:

```bash
python src/check_dataset.py
```

```bash
python src/data_cleaning.py
```

```bash
python src/data_to_database.py
```

```bash
python src/find_clusters.py
```

```bash
python src/model_from_database.py
```

```bash
python src/visualize_segments.py
```

**Not:** PostgreSQL bağlantısının önceden yapılandırılmış olması gerekir. Veritabanı bağlantısı sırasında şifre kullanıcıdan istenir.

## Sonuç

Bu proje kapsamında müşteri verileri analiz edilmiş, PostgreSQL veritabanına aktarılmış ve K-Means algoritması kullanılarak üç farklı müşteri segmenti oluşturulmuştur.

Elde edilen sonuçlar, müşterilerin gelir ve harcama davranışlarına göre farklı gruplarda incelenmesini sağlamıştır.