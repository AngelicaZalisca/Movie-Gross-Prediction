import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load all files

with open('./src/best_model.pkl', 'rb') as file_1:
  model = joblib.load(file_1)

def run():
  # Pembuatan form
  with st.form(key='fifa-2022-rmt-045'):
    budget = st.number_input('budget', min_value=1,value=1000000)
    genre = st.selectbox('genre', options=['Action', 'Adventure', 'Animation', 'Biography', 'Comedy', 'Crime', 'Drama', 'Family', 'Fantasy', 'History', 'Horror', 'Music', 'Musical', 'Mystery', 'Romance', 'Sci-Fi', 'Sport', 'Thriller', 'War', 'others'], help='Pilih Genre Film')
    country = st.selectbox('country', options=['Malta', 'New Zealand', 'China', 'Finland', 'Germany', 'United States', 'United kingdom', 'Lebanon', 'United Arab Emirates', 'South Africa', 'Others'], help='Pilih Country Film')
    runtime = st.number_input('runtime',value=90)
    year = st.number_input('year', min_value=2000, max_value=2025, value=2023, help='Pilih Tahun Rilis Film')
    rating = st.selectbox('rating', options=['G', 'PG', 'PG-13', 'R', 'NC-17', 'TV-PG'], help='Pilih Rating Film')
    score = st.number_input('score', min_value=1.0, max_value=10.0, value=5.0, help='Sertakan Score Film')
    votes = st.number_input('votes', min_value=1, value=2500)

    submitted = st.form_submit_button('Predict')


  new_data = pd.DataFrame({
    'budget': [budget],
    'genre': [genre],
    'country': [country],
    'runtime': [runtime],
    'year': [year],
    'rating': [rating],
    'score': [score],
    'votes': [votes]


    })
  st.dataframe(new_data)

  if submitted:
     # Prediksi gross revenue menggunakan model
    predicted_gross = model.predict(new_data)
    print(f"Prediksi Gross Revenue: {predicted_gross[0]:,.2f}")
    st.write('# Movie Gross : ', str(int(predicted_gross)))
    

if __name__ == '__main__':
    run()