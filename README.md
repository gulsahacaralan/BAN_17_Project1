# BAN_17_Project1
Bandırma 17 Eylül üniversitesi büyük veri ve yapay zeka projesi

Kaggle linki
https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data


house-prediction-projesi/
├── data/
│   └── train.csv           # Kaggle'dan indirdiğin veri
├── src/
│   ├── data_loader.py
│   ├── engineering.py
│   ├── model_trainer.py
│   └── app.py
├── tests/
│   └── test_engineering.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt

---

## 🏗️ Büyük Veri ve MLOps Ev Fiyat Tahmin Projesi - Detaylı Adımlar

### 1. **Veri Seti Hazırlığı**
- **Kaynak:** Kaggle House Prices Advanced Regression Techniques yarışması
- **Dosya:** `data/train.csv`
- **Açıklama:** Ev fiyatlarını tahmin etmek için kullanılan gerçek dünya veri seti
- **Neden Bu Veri Seti:** Üniversite öğrencileri için anlaşılır özellikler içeriyor (metrekare, yaş, oda sayısı vb.)

### 2. **Spark ile Veri Okuma**
- **Dosya:** `src/data_loader.py`
- **Kod:**
```python
def load_data_with_spark(path):
    spark = SparkSession.builder.appName("HousePriceAnalysis").getOrCreate()
    df_spark = spark.read.csv(path, header=True, inferSchema=True)
    return df_spark.toPandas()
```
- **Açıklama:** PySpark kullanarak büyük veri işleme simülasyonu
- **Çıktı:** Pandas DataFrame formatında veri

### 3. **Pandas ile Feature Engineering**
- **Dosya:** `src/engineering.py`
- **Oluşturulan Özellikler:**
  - `TotalSF`: TotalBsmtSF + 1stFlrSF + 2ndFlrSF (Toplam metrekare)
  - `HouseAge`: YrSold - YearBuilt (Ev yaşı)
- **Seçilen Özellikler:** TotalSF, HouseAge, GrLivArea, FullBath
- **Hedef Değişken:** SalePrice

### 4. **Unit Testleri**
- **Dosya:** `tests/test_engineering.py`
- **Test Edilen:** Feature engineering fonksiyonlarının doğruluğu
- **Araç:** pytest
- **Örnek Test:** TotalSF ve HouseAge hesaplamalarının kontrolü

### 5. **MLflow Entegrasyonu ile Model Eğitimi**
- **Dosya:** `src/model_trainer.py`
- **Model:** Random Forest Regressor (n_estimators=100)
- **Kayıt Edilen:**
  - Parametreler: n_estimators
  - Metrikler: MSE (Mean Squared Error)
  - Model: Eğitilmiş model dosyası
- **MLflow UI:** http://localhost:5000

### 6. **Streamlit Web Arayüzü**
- **Dosya:** `src/app.py`
- **Özellikler:**
  - Kullanıcı giriş formu (sidebar)
  - Gerçek zamanlı fiyat tahmini
  - Veri görselleştirmesi (Plotly scatter plot)
- **Port:** 8501

### 7. **Model Sonuçlarının MLflow'da Görüntülenmesi**
- **Otomatik Kayıt:** Her model eğitimi MLflow'a kaydedilir
- **Görüntülenebilir:** Parametreler, metrikler ve model versiyonları
- **Erişim:** MLflow UI üzerinden tüm deneyler takip edilebilir

### 8. **Özelliklere Göre Sorular ve Cevaplar**
- **Dosya:** `src/app.py` (gelecek özellik)
- **Plan:** Kullanıcı sorularına göre dinamik cevaplar
- **Örnek:** "En pahalı ev özellikleri nelerdir?" gibi sorulara veri tabanlı cevaplar

## 🐳 Docker ve Dağıtım
- **Dockerfile:** Python 3.9, Java (Spark için), gerekli paketler
- **docker-compose.yml:** Streamlit ve MLflow servisleri
- **Çalıştırma:** `docker-compose up --build`

## 📦 Teknoloji Stack
- **Big Data:** PySpark
- **Data Processing:** Pandas
- **ML:** Scikit-learn (Random Forest)
- **MLOps:** MLflow
- **Web UI:** Streamlit
- **Visualization:** Plotly
- **Testing:** pytest
- **Container:** Docker

## 🎯 Eğitim Amaçları
- Büyük veri işleme konseptleri
- Feature engineering pratikleri
- MLOps pipeline kurulumu
- Web uygulaması geliştirme
- Containerization ve deployment


--


🛠️ Nasıl Çalıştırılır?

data/train.csv dosyasını klasöre koy.

Terminale gel: docker-compose up --build yaz.

Tarayıcıda localhost:8501 ile Streamlit'i, localhost:5000 ile MLflow'u aç.
