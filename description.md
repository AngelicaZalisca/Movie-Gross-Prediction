# Judul Project
`Milestone 2 : Movie Gross Revenue Prediction`

## Repository Outline
`1. README.md - Penjelasan gambaran umum project  `

`2. P1M2_angelica.ipynb - Notebook utama berisi proses eksplorasi data, feature engineering, training model, evaluasi, dan hyperparameter tuning  `

`3. P1M2_angelica_inf.ipynb - Notebook untuk model inference menggunakan data baru  `

`4. P1M2_angelica_conceptual.txt - Jawaban conceptual problems terkait machine learning  `

`5. best_model.pkl - Model Gradient Boosting terbaik hasil tuning (tidak diupload ke GitHub, diupload ke Google Drive)  `

`6. url.txt - Berisi URL dataset, URL model, dan URL deployment  `

`7. deployment/ - Folder berisi source code dan file terkait deployment aplikasi `

`8. movies.csv - dataset yang digunakan dalam project ` 

## Problem Background
`Industri film sering menghadapi tantangan dalam memprediksi keuntungan dari sebuah film sebelum dirilis. Keuntungan film sangat dipengaruhi oleh berbagai faktor seperti genre, durasi, tahun rilis, negara produksi, dan elemen-elemen lain yang terkait dengan produksi dan pemasaran film. Dengan adanya model yang efektif untuk memprediksi gross revenue berdasarkan atribut-atribut tersebut, produser dan staf film lainnya dapat membuat keputusan yang lebih tepat dalam merencanakan produksi film agar memperoleh keuntungan dan hasil yang maksimal.`

## Project Output
`Output dari project ini adalah model machine learning berbasis Gradient Boosting yang dapat memprediksi gross revenue film berdasarkan fitur-fitur film. Model ini juga dilengkapi dengan pipeline preprocessing dan hyperparameter tuning untuk performa optimal. Selain itu, terdapat notebook inference untuk mencoba prediksi pada data baru.`

## Data
`Dataset yang digunakan berasal dari Kaggle (https://www.kaggle.com/datasets/danielgrijalvas/movies/data) berisi 6820 film dengan 15+ atribut seperti budget, genre, country, rating, runtime, score, votes, dan gross revenue. Dataset memiliki beberapa missing value terutama pada fitur budget dan gross revenue yang telah ditangani dengan imputasi dan penghapusan data yang tidak lengkap.`

## Method
`Metode yang digunakan adalah supervised learning untuk regresi dengan beberapa model: KNN, SVM, Decision Tree, Random Forest, dan Gradient Boosting. Model dievaluasi menggunakan cross-validation dengan metric RMSE. Model terbaik (Gradient Boosting) dioptimasi dengan hyperparameter tuning menggunakan GridSearchCV untuk meningkatkan performa prediksi.`

## Stacks
`- Bahasa pemrograman: Python`

`- Library utama: pandas, numpy, matplotlib, seaborn, scikit-learn`

`- Tools: Jupyter Notebook`

`- Model deployment: Streamlit, Docker`

## Reference
`Dataset: https://www.kaggle.com/datasets/danielgrijalvas/movies/data`

`Model Deployment URL:https://huggingface.co/spaces/AngelicaZalisca/movie-gross-revenue-prediction/tree/main/src`

`Model File URL: https://drive.google.com/file/d/1CDo5lvhsahMC8_dURrbmM8feAonkviNb/view?usp=sharing`

---

**Referensi tambahan:**
- [Basic Writing and Syntax on Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Contoh readme](https://github.com/fahmimnalfrzki/Swift-XRT-Automation)
- [Another example](https://github.com/sanggusti/final_bangkit) (**Must read**)
- [Additional reference](https://www.freecodecamp.org/news/how-to-write-a-good-readme-file/)