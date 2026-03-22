import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_data_with_spark
from engineering import apply_features
from model_trainer import train_house_model

st.set_page_config(page_title="Big Data & MLops Demo", layout="wide")

st.title("🏡 Üniversite Eğitimi: Büyük Veriden Ürüne")
st.write("Spark, MLflow, Docker ve Streamlit Entegrasyonu")

# Veri Yükleme ve İşleme
try:
    raw_df = load_data_with_spark("data/train.csv")
    data = apply_features(raw_df)
    model, mse = train_house_model(data)

    # Sidebar Girişleri
    st.sidebar.header("🏠 Ev Parametreleri")
    sf = st.sidebar.slider("Toplam Metrekare", 500, 5000, 1500)
    age = st.sidebar.slider("Evin Yaşı", 0, 100, 20)
    living = st.sidebar.number_input("Yaşam Alanı", 500, 4000, 1200)
    bath = st.sidebar.selectbox("Banyo", [1, 2, 3, 4])

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🔮 Model Tahmini")
        if st.button("Tahmin Et"):
            pred = model.predict([[sf, age, living, bath]])[0]
            st.metric("Tahmini Fiyat", f"${pred:,.2f}")
            st.success(f"MLflow Kayıtlı MSE: {mse:,.2f}")

    with col2:
        st.subheader("📈 Veri Dağılımı")
        fig = px.scatter(data, x="TotalSF", y="SalePrice", color="HouseAge", 
                         title="Metrekare vs Fiyat (Renk: Yaş)")
        st.plotly_chart(fig, use_container_width=True)

except Exception as e:
    st.error(f"Veri yüklenemedi. Lütfen data/train.csv dosyasını kontrol edin. Hata: {e}")