import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def run():
    # element title
    st.title("FIFA Data Exploration")

    # header

    # element gambar
    st.image('https://cdn1-production-images-kly.akamaized.net/h3OnJ4GEag0lorTHikKLYRHTfjg=/800x450/smart/filters:quality(75):strip_icc():format(webp)/kly-media-production/medias/3101311/original/012221400_1586837280-HL.jpg', caption='source: google.com')

    st.markdown('## Latar Belakang')

    st.markdown('''
                Menurut laporan [FIFA 2022](https://publications.fifa.com/en/annual-report-2021/around-fifa/professional-football-2021/), jumlah pemain sepakbola pada tahun 2021 kurang lebih sebanyak 130.000 pemain. Namun, dalam dataset yang digunakan pada kali ini, hanya mencakup 20.000 pemain saja.

                Project kali ini bertujuan untuk memprediksi rating pemain FIFA 2022 sehingga semua pemain sepak bola profesional dapat diketahui ratingnya dan tidak menutup kemungkinan untuk lahirnya talenta/wonderkid baru.

                Project ini akan dibuat menggunakan algoritma Linear Regresison dan akan dievaluasi dengan menggunakan metrics MAE (Mean Absolute Error).
                ''')

    st.header('Dataset')
    st.markdown('Rating dan atribut pemain FIFA 2022 yang diambil dari web Sofifa.com')
    # load data dengan pandas
    data = pd.read_csv('https://raw.githubusercontent.com/FTDS-learning-materials/phase-1/refs/heads/v2.3/w1/P1W1D1PM%20-%20Machine%20Learning%20Problem%20Framing.csv')
    data.rename(columns={'ValueEUR': 'Price', 'Overall': 'Rating'}, inplace=True)
    # tampilkan dataframe
    st.dataframe(data)

    # EDA
    st.header('Exploratory Data Analyst')

    st.subheader('Player Rating Distribution')

    # rating histogram
    fig = plt.figure(figsize=(16, 5))
    plt.subplot(1, 2, 1)
    sns.histplot(data['Rating'], kde=True, bins=30)
    plt.title('Histogram of Rating')
    # menampilkan matplotlib chart
    st.pyplot(fig)

    st.markdown('''
    Dari grafik ini terlihat bahwa
    ''')

    # weight vs height
    st.subheader('Weight vs Height')
    # plotly chart
    fig = px.scatter(data, x='Weight',y='Height',hover_name='Name')
    st.plotly_chart(fig)

    # visualisas based on user input
    st.subheader('Player Stat Distribution')

    # nama kolom yang ada 'Total'-nya
    nama_kolom = data.columns
    total_cols = [col for col in nama_kolom if 'Total' in col]
    # user input
    pilihan = st.selectbox('Pilih kolom untuk divisualisasikan', options=total_cols)
    st.write("You selected :", pilihan)

    # visualisasi
    fig = plt.figure(figsize=(16, 5))
    plt.subplot(1, 2, 1)
    sns.histplot(data[pilihan], kde=True, bins=30)
    plt.title(f'Histogram of {pilihan}')
    # menampilkan matplotlib chart
    st.pyplot(fig)

    fig = px.histogram(data, x=pilihan, hover_name='Name')
    st.plotly_chart(fig)

if __name__ == '__main__':
    run()