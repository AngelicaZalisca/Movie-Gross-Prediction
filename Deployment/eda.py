import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from PIL import Image

def run():
    # Membuat Title
    st.title('Movie Gross Revenue Prediction')

    # Membuat Sub Header
    st.subheader('Page ini berisi Exploratory Data Analysis dari dataset movies by Angelica')

    # Menambah gambar
    gambar = Image.open('./src/film.webp')
    st.image(gambar, caption='Dunia Perfilm-an')

    # Menambah Teks
    st.write('Page ini dibuat oleh *Angelica Zalisca*')
    st.write('### Data Frame')

    # Menampilkan Dataframe
    df = pd.read_csv("D:/movie-gross-revenue-prediction/src/movies.csv")
    st.dataframe(df)

    # 1. Distribusi target variable (gross)
    st.write('### Distribusi target variable (gross)')
    plt.figure(figsize=(8,5))
    sns.histplot(df['gross'], bins=50, kde=True)
    plt.title('Distribusi Gross Revenue')
    st.pyplot(plt)

    # 2. Korelasi antara budget dan gross
    st.write('### Korelasi antara budget dan gross')
    plt.figure(figsize=(8,5))
    sns.scatterplot(x='budget', y='gross', data=df)
    plt.title('Budget vs Gross Revenue')
    st.pyplot(plt)

    # 3. Rata-rata gross berdasarkan genre
    st.write('### Rata-rata gross berdasarkan genre')
    plt.figure(figsize=(12,6))
    genre_gross = df.groupby('genre')['gross'].mean().sort_values(ascending=False)
    sns.barplot(x=genre_gross.index, y=genre_gross.values)
    plt.xticks(rotation=45)
    plt.title('Rata-rata Gross Revenue per Genre')
    st.pyplot(plt)

    # 4. Jumlah film per tahun
    st.write('### Jumlah film per tahun')
    plt.figure(figsize=(10,5))
    sns.countplot(x='year', data=df)
    plt.title('Jumlah Film per Tahun')
    plt.xticks(rotation=90)
    st.pyplot(plt)

    # 5. Rata-rata gross berdasarkan country
    st.write('### Rata-rata gross berdasarkan country')
    country_gross = df.groupby('country')['gross'].mean().sort_values(ascending=False).head(10)
    plt.figure(figsize=(10,5))
    sns.barplot(x=country_gross.index, y=country_gross.values)
    plt.title('Top 10 Negara dengan Rata-rata Gross Tertinggi')
    st.pyplot(plt)

    # 6. Korelasi numerik
    st.write('### Korelasi numerik')
    plt.figure(figsize=(8,6))
    sns.heatmap(df[['budget', 'runtime', 'score', 'votes', 'gross']].corr(), annot=True, cmap='coolwarm')
    plt.title('Korelasi Fitur Numerik')
    st.pyplot(plt)

    # 7. Boxplot gross berdasarkan rating
    st.write('### Boxplot gross berdasarkan rating')
    plt.figure(figsize=(8,5))
    sns.boxplot(x='rating', y='gross', data=df)
    plt.title('Gross Revenue berdasarkan Rating Film')
    st.pyplot(plt)


if __name__ == '__main__':
    run()