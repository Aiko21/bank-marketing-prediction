# PROJECT JOURNAL CASE 1
## Bank Marketing Subscription Prediction




--------------------------------------------
# SECTION 01 — DATASET AUDIT SUMMARY
--------------------------------------------

## Tujuan

Melakukan validasi awal terhadap dataset untuk memastikan data yang digunakan sesuai dengan dokumentasi resmi, memiliki kualitas yang memadai, dan layak digunakan untuk proses analisis serta pemodelan machine learning.

---

## Business Perspective

Keputusan bisnis yang baik hanya dapat dihasilkan dari data yang berkualitas. Sebelum membangun model prediksi nasabah yang berpotensi berlangganan deposito, perlu dipastikan bahwa dataset tidak mengandung masalah mendasar seperti duplikasi berlebihan, missing value yang tidak teridentifikasi, atau distribusi target yang dapat menyebabkan bias model.

Tahap ini bertujuan mengurangi risiko pengambilan keputusan bisnis yang salah akibat kualitas data yang buruk.

---

## Data Science Perspective

Tahap Dataset Audit merupakan fondasi dari seluruh proses machine learning. Kesalahan pada tahap awal akan berdampak pada seluruh tahapan berikutnya, termasuk EDA, feature engineering, model training, dan evaluasi.

Prinsip yang digunakan:

Garbage In = Garbage Out

---

## Methodology

Aktivitas yang dilakukan:

1. Dataset Loading Validation
2. Dataset Structure Verification
3. Missing Value Audit
4. Unknown Value Audit
5. Duplicate Audit
6. Target Distribution Audit
7. Imbalance Assessment

---

## Findings

### Dataset Structure

Dataset berhasil dimuat dengan benar.

Shape Dataset:

- Rows: 41,188
- Columns: 21

Komposisi:

- 20 Feature
- 1 Target Variable (y)

Dataset sesuai dengan dokumentasi resmi Bank Marketing Dataset.

---

### Data Type Assessment

Komposisi tipe data:

- Integer Features : 5
- Float Features : 5
- Categorical Features : 11

Dataset memiliki kombinasi fitur numerik dan kategorikal yang sesuai untuk algoritma supervised machine learning berbasis tabular.

---

### Missing Value Assessment

Hasil pemeriksaan missing value:

Total Missing Value = 0

Tidak ditemukan missing value eksplisit (NaN).

---

### Hidden Missing Value Assessment

Ditemukan penggunaan kategori "unknown" sebagai missing value terselubung.

Distribusi:

| Feature | Unknown Count |
|----------|----------:|
| job | 330 |
| marital | 80 |
| education | 1731 |
| default | 8597 |
| housing | 990 |
| loan | 990 |

Temuan paling signifikan:

default memiliki 8.597 nilai unknown (20,87% dari dataset).

---

### Duplicate Assessment

Jumlah duplicate rows:

12 records

Persentase duplicate:

0,029%

Jumlah tersebut sangat kecil dibandingkan total observasi.

---

### Target Distribution Assessment

Distribusi target:

| Target | Count | Percentage |
|----------|----------:|----------:|
| no | 36.548 | 88,73% |
| yes | 4.640 | 11,27% |

Dataset menunjukkan kondisi class imbalance.

Mayoritas nasabah tidak berlangganan deposito.

---

## Decision

### Missing Value

Tidak diperlukan imputasi missing value eksplisit.

---

### Unknown Value

Nilai "unknown" akan dipertahankan sebagai kategori valid pada tahap awal analisis.

Alasan:

Dalam konteks bisnis, informasi yang tidak diketahui dapat mengandung sinyal perilaku yang relevan terhadap target.

---

### Duplicate

12 duplicate rows akan dihapus pada tahap Data Cleaning.

Alasan:

- Jumlah sangat kecil
- Tidak memberikan informasi tambahan
- Mengurangi potensi bias

---

### Evaluation Strategy

Karena dataset bersifat imbalanced, Accuracy tidak akan digunakan sebagai metrik utama.

Metrik utama yang akan digunakan:

- Recall
- F1 Score
- ROC-AUC
- PR-AUC

Accuracy hanya digunakan sebagai metrik pendukung.

---

### Risk Assessment

Risiko terbesar yang teridentifikasi:

1. Class Imbalance
2. Hidden Missing Value (unknown)
3. Potensi Data Leakage (akan dianalisis pada tahap berikutnya)

---




------------------------------------------------
# SECTION 02 — DATA UNDERSTANDING SUMMARY
------------------------------------------------

## Tujuan

Memahami karakteristik setiap fitur yang tersedia dalam dataset serta membangun hipotesis awal mengenai faktor-faktor yang berpotensi memengaruhi keputusan nasabah untuk berlangganan deposito.

Tahap ini dilakukan sebelum Exploratory Data Analysis (EDA) agar proses analisis memiliki arah yang jelas.

---

## Business Perspective

Tidak semua variabel memiliki nilai bisnis yang sama.

Memahami makna bisnis setiap fitur membantu menjawab pertanyaan:

- Faktor apa yang paling memengaruhi keputusan nasabah?
- Faktor mana yang dapat dikendalikan oleh bank?
- Faktor mana yang hanya menjadi indikator kondisi ekonomi?

Pemahaman ini penting agar model yang dibangun tidak hanya akurat, tetapi juga dapat digunakan untuk mendukung pengambilan keputusan bisnis.

---

## Data Science Perspective

Tahap Data Understanding bertujuan:

- Memahami distribusi data
- Mengidentifikasi fitur potensial
- Mengidentifikasi fitur bermasalah
- Mengidentifikasi risiko data leakage
- Menentukan strategi feature engineering

---

## Methodology

Aktivitas yang dilakukan:

1. Data Dictionary Generation
2. Data Type Review
3. Numerical Feature Profiling
4. Categorical Feature Profiling
5. Business Hypothesis Development
6. Leakage Assessment

---

## Findings

### Data Dictionary

Dataset terdiri dari:

| Jenis Fitur | Jumlah |
|----------|----------:|
| Numerical | 10 |
| Categorical | 10 |
| Target | 1 |

Total:

21 kolom.

---

### Numerical Feature Assessment

Fitur numerik:

- age
- duration
- campaign
- pdays
- previous
- emp.var.rate
- cons.price.idx
- cons.conf.idx
- euribor3m
- nr.employed

---

### Categorical Feature Assessment

Fitur kategorikal:

- job
- marital
- education
- default
- housing
- loan
- contact
- month
- day_of_week
- poutcome

---

### Feature Cardinality Review

Temuan penting:

default

Distribusi:

- no = 32.588
- unknown = 8.597
- yes = 3

Kategori yes sangat jarang muncul.

---

education

Kategori:

- university.degree
- high.school
- professional.course
- basic.9y
- basic.6y
- basic.4y
- unknown
- illiterate

Kategori illiterate hanya memiliki 18 observasi.

---

poutcome

Distribusi:

- nonexistent = 35.563
- failure = 4.252
- success = 1.373

Hipotesis awal:

Nasabah dengan riwayat kampanye sukses sebelumnya memiliki peluang lebih besar untuk menerima deposito.

---

### Numerical Distribution Review

Temuan penting:

duration

- Mean = 258 detik
- Maximum = 4.918 detik

Durasi percakapan sangat bervariasi.

---

campaign

- Maximum = 56 kontak

Beberapa nasabah dihubungi berkali-kali dalam kampanye yang sama.

---

pdays

Mayoritas bernilai:

999

Interpretasi:

Sebagian besar nasabah belum pernah dihubungi sebelumnya.

---

### Economic Indicator Features

Dataset memiliki fitur ekonomi makro:

- emp.var.rate
- cons.price.idx
- cons.conf.idx
- euribor3m
- nr.employed

Keunggulan utama dataset ini dibanding versi bank-full.csv adalah tersedianya indikator ekonomi yang memungkinkan analisis lebih mendalam terhadap faktor eksternal yang memengaruhi keberhasilan kampanye.

---

### Data Leakage Assessment

Temuan paling penting:

Feature:

duration

Menurut dokumentasi resmi dataset, nilai duration baru diketahui setelah percakapan telemarketing selesai dilakukan.

Artinya fitur tersebut tidak tersedia ketika bank ingin memutuskan siapa yang akan dihubungi.

Feature ini berpotensi menyebabkan data leakage.

---

## Decision

### Duration Strategy

Project akan menggunakan dua skenario:

#### Model Benchmark

Menggunakan seluruh fitur termasuk duration.

Tujuan:

Mengukur performa maksimum yang dapat dicapai model.

---

#### Model Production

Menghapus duration.

Tujuan:

Mensimulasikan kondisi implementasi nyata sebelum telemarketing dilakukan.

---

### Feature Monitoring

Feature yang akan mendapatkan perhatian khusus selama EDA:

- duration
- campaign
- previous
- poutcome
- euribor3m
- education
- default

---

### EDA Focus

Tahap EDA akan difokuskan untuk menjawab:

1. Faktor demografi apa yang paling memengaruhi subscription?
2. Apakah riwayat kampanye sebelumnya memengaruhi keberhasilan kampanye saat ini?
3. Apakah kondisi ekonomi memengaruhi minat deposito?
4. Apakah terdapat pola perilaku yang dapat digunakan untuk meningkatkan efektivitas kampanye?

---





-----------------------------------------
# SECTION 03 — DATA CLEANING SUMMARY
-----------------------------------------

## Tujuan

Meningkatkan kualitas dataset dengan mengidentifikasi dan menangani permasalahan data yang dapat memengaruhi proses analisis dan pemodelan machine learning.

Tahap ini berfokus pada:

- Duplicate Handling
- Unknown Value Assessment
- Data Type Validation
- Leakage Assessment

---

## Business Perspective

Kualitas data memiliki pengaruh langsung terhadap kualitas keputusan bisnis yang dihasilkan oleh model.

Data yang duplikat, tidak konsisten, atau mengandung informasi yang tidak tersedia pada saat prediksi dapat menyebabkan model memberikan rekomendasi yang tidak akurat dan berisiko merugikan proses bisnis.

---

## Data Perspective

Tahap data cleaning bertujuan memastikan bahwa:

- Dataset representatif
- Tidak terjadi data leakage
- Struktur data konsisten
- Data siap digunakan pada tahap EDA dan Feature Engineering

Prinsip:

Garbage In = Garbage Out

---

## Methodology

Aktivitas yang dilakukan:

1. Duplicate Assessment
2. Duplicate Removal
3. Unknown Value Assessment
4. Data Type Validation
5. Leakage Assessment

---

## Findings

### Duplicate Assessment

Ditemukan:

- Duplicate Rows = 12
- Persentase = 0,0291%

Shape sebelum cleaning:

(41.188, 21)

Shape setelah cleaning:

(41.176, 21)

Jumlah duplikasi sangat kecil dibanding total observasi.

---

### Unknown Value Assessment

Ditemukan penggunaan kategori "unknown" sebagai missing value terselubung.

Distribusi:

| Feature | Unknown Count | Percentage |
|----------|----------:|----------:|
| default | 8.596 | 20,88% |
| education | 1.730 | 4,20% |
| housing | 990 | 2,40% |
| loan | 990 | 2,40% |
| job | 330 | 0,80% |
| marital | 80 | 0,19% |

Temuan paling signifikan terdapat pada fitur:

default

yang memiliki lebih dari 20% kategori unknown.

---

### Data Type Validation

Seluruh fitur berhasil terbaca sesuai tipe data yang diharapkan.

Komposisi:

Numerical Features:

- age
- duration
- campaign
- pdays
- previous
- emp.var.rate
- cons.price.idx
- cons.conf.idx
- euribor3m
- nr.employed

Categorical Features:

- job
- marital
- education
- default
- housing
- loan
- contact
- month
- day_of_week
- poutcome

Target:

- y

Tidak ditemukan anomali tipe data.

---

### Leakage Assessment

Ditemukan satu fitur yang berpotensi menyebabkan data leakage.

Feature:

duration

Berdasarkan dokumentasi resmi dataset, duration merupakan durasi percakapan telemarketing yang baru diketahui setelah panggilan selesai dilakukan.

Artinya fitur ini tidak tersedia ketika bank ingin menentukan calon nasabah yang akan dihubungi.

---

## Decision

### Duplicate Strategy

12 duplicate rows dihapus dari dataset.

Alasan:

- Persentase sangat kecil
- Tidak menambah informasi baru
- Mengurangi risiko bias pada proses training

---

### Unknown Strategy

Kategori "unknown" akan dipertahankan pada tahap awal.

Alasan:

Dalam konteks bisnis, informasi yang tidak diketahui dapat mengandung sinyal perilaku yang relevan terhadap target.

Evaluasi lebih lanjut akan dilakukan pada tahap EDA dan Feature Engineering.

---

### Data Type Strategy

Tidak diperlukan perubahan tipe data.

Dataset telah sesuai dengan kebutuhan algoritma machine learning yang akan digunakan.

---

### Leakage Strategy

Project akan menggunakan dua skenario pemodelan.

#### Benchmark Model

Menggunakan seluruh fitur termasuk duration.

Tujuan:

Mengukur performa maksimum model.

---

#### Production Model

Menghapus duration.

Tujuan:

Mensimulasikan kondisi implementasi nyata sebelum telemarketing dilakukan.

---

## Risk Assessment

Risiko yang masih perlu dianalisis pada tahap berikutnya:

1. Class Imbalance
2. Dominasi kategori unknown pada fitur default
3. Distribusi outlier pada fitur numerik
4. Pengaruh duration terhadap performa model

---




---------------------------------------
# SECTION 04 — EDA BUSINESS SUMMARY
---------------------------------------

## Tujuan

Melakukan Exploratory Data Analysis (EDA) untuk memahami faktor-faktor yang memengaruhi keputusan nasabah dalam berlangganan deposito berjangka.

Tahap ini bertujuan menemukan pola bisnis yang dapat digunakan untuk:

- meningkatkan efektivitas kampanye pemasaran,
- membantu proses feature engineering,
- membantu interpretasi model,
- dan mendukung rekomendasi bisnis.

---

## Business Perspective

Bank tidak hanya membutuhkan model yang akurat, tetapi juga pemahaman mengenai karakteristik nasabah yang paling berpotensi menerima penawaran deposito.

Insight yang ditemukan pada tahap ini dapat digunakan untuk meningkatkan efisiensi kampanye telemarketing dan mengurangi biaya pemasaran.

---

## Data Perspective

EDA digunakan untuk:

- memahami distribusi target,
- mengidentifikasi fitur potensial,
- menemukan pola hubungan antara fitur dan target,
- membangun hipotesis untuk proses modeling.

---

## Methodology

Analisis dilakukan terhadap:

1. Target Variable
2. Demographic Features
3. Education Features
4. Previous Campaign Outcome
5. Economic Indicators

---

## Findings

### 1. Target Distribution

Distribusi target:

| Target | Percentage |
|----------|----------:|
| No | 88,73% |
| Yes | 11,27% |

Temuan:

Tingkat keberhasilan kampanye relatif rendah.

Hanya sekitar 1 dari 9 nasabah yang menerima penawaran deposito.

---

### 2. Age Analysis

Rata-rata usia:

| Target | Mean Age |
|----------|----------:|
| No | 39,91 |
| Yes | 40,91 |

Temuan:

Perbedaan usia relatif kecil.

Namun kelompok yang menerima deposito memiliki variasi usia yang lebih besar dibanding kelompok yang menolak.

Kesimpulan sementara:

Usia kemungkinan bukan faktor dominan.

---

### 3. Job Analysis

Top conversion rate berdasarkan pekerjaan:

| Job | Conversion Rate |
|----------|----------:|
| Student | 31,43% |
| Retired | 25,26% |
| Unemployed | 14,20% |
| Admin | 12,97% |
| Management | 11,22% |

Temuan:

Kelompok student dan retired memiliki conversion rate jauh di atas rata-rata dataset (11,27%).

---

### Business Interpretation

Student:

Kemungkinan tertarik pada produk tabungan atau investasi awal.

Retired:

Cenderung memiliki profil risiko lebih konservatif dan mencari instrumen investasi yang stabil.

---

### 4. Education Analysis

Top conversion rate berdasarkan pendidikan:

| Education | Conversion Rate |
|----------|----------:|
| Illiterate | 22,22% |
| Unknown | 14,51% |
| University Degree | 13,72% |
| Professional Course | 11,35% |

Temuan:

University Degree menunjukkan tingkat konversi yang relatif tinggi.

Kategori Illiterate memiliki conversion tertinggi tetapi jumlah observasinya sangat kecil sehingga belum dapat dianggap representatif.

---

### Business Interpretation

Nasabah dengan pendidikan tinggi kemungkinan memiliki pemahaman yang lebih baik terhadap produk keuangan dan investasi.

---





----------------------------------------------
### 5. Previous Campaign Outcome Analysis
----------------------------------------------

## Tujuan

Menentukan strategi transformasi fitur yang akan digunakan pada proses modeling.

---

## Business Perspective

Transformasi fitur harus mempertahankan informasi bisnis yang relevan dan menghindari hilangnya informasi penting yang dapat memengaruhi keputusan model.

---

## Data Perspective

Feature engineering dilakukan untuk:

- meningkatkan kualitas informasi,
- meningkatkan performa model,
- meningkatkan interpretabilitas model.

---

Conversion rate:

| Previous Outcome | Conversion Rate |
|----------|----------:|
| Success | 65,11% |
| Failure | 14,23% |
| Nonexistent | 8,83% |

Temuan:

Nasabah yang pernah berhasil menerima kampanye sebelumnya memiliki probabilitas sangat tinggi untuk menerima penawaran kembali.

---

### Business Interpretation

Riwayat keberhasilan kampanye sebelumnya merupakan indikator perilaku yang sangat kuat.

---

### 6. Economic Indicator Analysis

Rata-rata indikator ekonomi:

#### Nasabah Tidak Subscribe

- emp.var.rate = 0,25
- euribor3m = 3,81
- nr.employed = 5176

#### Nasabah Subscribe

- emp.var.rate = -1,23
- euribor3m = 2,12
- nr.employed = 5095

Temuan:

Kelompok yang menerima deposito cenderung muncul pada kondisi ekonomi yang berbeda dibanding kelompok yang menolak.

---

### Business Interpretation

Suku bunga pasar dan kondisi ekonomi makro kemungkinan memengaruhi minat masyarakat terhadap produk deposito.

---

## Findings

### Outlier Assessment

Feature dengan jumlah outlier tertinggi:

| Feature | Outlier Count |
|----------|----------:|
| previous | 5625 |
| duration | 2963 |
| campaign | 2406 |
| pdays | 1515 |
| age | 468 |

---

### Cardinality Assessment

Seluruh fitur kategorikal memiliki cardinality rendah.

Tidak ditemukan fitur dengan jumlah kategori yang berlebihan.

---

### Outlier Strategy

Tidak dilakukan penghapusan outlier.

Alasan:

Outlier yang ditemukan masih memiliki makna bisnis yang valid.

---

### Encoding Strategy

Menggunakan:

One-Hot Encoding

untuk seluruh fitur kategorikal.

---

### Leakage Strategy

Dua dataset akan digunakan:

Benchmark Model:
- menggunakan duration

Production Model:
- menghapus duration

---
### Unknown Category Assessment

Dilakukan evaluasi terhadap seluruh kategori "unknown" untuk menentukan apakah kategori tersebut perlu dipertahankan atau digabung dengan kategori lain.

Hasil evaluasi menunjukkan bahwa beberapa kategori unknown memiliki conversion rate yang berbeda secara signifikan dibanding kategori lain.

Contoh:

default

- no = 12,88%
- unknown = 5,15%

Perbedaan ini menunjukkan bahwa kategori unknown mengandung informasi bisnis yang relevan.

#### Decision

Seluruh kategori "unknown" dipertahankan sebagai kategori valid.

Tidak dilakukan imputasi maupun penggabungan kategori.

### Feature Importance Candidates

Feature yang diprediksi akan menjadi kandidat penting pada modeling:

1. poutcome
2. previous
3. campaign
4. education
5. euribor3m
6. emp.var.rate

---

### Business Segmentation Candidates

Segmen yang layak menjadi prioritas kampanye:

- Student
- Retired
- University Degree
- Nasabah dengan previous campaign success

---

### Marketing Recommendation

Bank dapat mempertimbangkan:

1. Prioritaskan nasabah dengan riwayat kampanye sukses.
2. Fokus pada kelompok retired dan student.
3. Integrasikan indikator ekonomi ke dalam strategi pemasaran.
4. Gunakan model prediksi untuk memfilter calon nasabah sebelum kampanye dilakukan.

---

## Risk Assessment

Insight pada tahap ini masih bersifat deskriptif.

Validasi lebih lanjut diperlukan melalui:

- Feature Engineering
- Modeling
- SHAP Analysis




------------------------------------------------
# SECTION 06 — BASELINE LOGISTIC REGRESSION
------------------------------------------------

## Findings

Model Logistic Regression berhasil dilatih menggunakan seluruh fitur.

Hasil evaluasi:

- ROC AUC : 0.9403
- Recall : 0.91
- Precision : 0.45
- F1 Score = 0.60

Model menunjukkan kemampuan yang sangat baik dalam mengidentifikasi nasabah yang berpotensi berlangganan deposito.

---

## Objective

Meningkatkan stabilitas proses training dengan melakukan standardization pada fitur numerik.

## Findings

Setelah dilakukan StandardScaler:

- Model berhasil konvergen dalam 72 iterasi
- ROC AUC meningkat dari 0.9394 menjadi 0.9403

## Business Interpretation

Model memiliki recall yang tinggi sehingga mampu mengidentifikasi sebagian besar nasabah potensial.

Konsekuensinya adalah meningkatnya jumlah false positive yang menyebabkan sebagian calon nasabah yang tidak tertarik tetap dihubungi oleh tim marketing.

Strategi ini masih dianggap dapat diterima karena biaya kehilangan calon nasabah potensial lebih besar dibanding biaya tambahan kontak marketing.

## Decision

Logistic Regression ditetapkan sebagai baseline model pertama.




----------------------------------
# Random Forest Baseline
----------------------------------

## Objective

Menguji model ensemble berbasis decision tree sebagai alternatif dari Logistic Regression.

## Findings

Hasil evaluasi:

- ROC AUC = 0.9446
- Precision = 0.44
- Recall = 0.94
- F1 Score = 0.60

## Comparison Against Logistic Regression

Random Forest menghasilkan ROC AUC dan Recall yang lebih tinggi dibanding Logistic Regression.

Perbedaan Precision sangat kecil dan masih dapat diterima.

## Business Interpretation

Random Forest mampu menemukan lebih banyak calon nasabah potensial yang kemungkinan akan berlangganan deposito.

Hal ini mengurangi risiko kehilangan peluang penjualan meskipun menghasilkan sedikit tambahan false positive.

## Decision

Random Forest menjadi kandidat model terbaik sementara.

# Baseline Model Comparison

| Model | ROC AUC | Precision | Recall | F1 Score |
|---------|---------:|---------:|---------:|---------:|
| Logistic Regression | 0.9403 | 0.45 | 0.91 | 0.60 |
| Random Forest | 0.9446 | 0.44 | 0.94 | 0.60 |
| XGBoost | 0.9514 | 0.65 | 0.56 | 0.60 |

# Skenario 1

Jika tujuan bank:

Mengurangi biaya telemarketing, 

maka:

XGBoost menang

karena:

lebih sedikit false positive


# Skenario 2

Jika tujuan bank:

Jangan sampai kehilangan calon nasabah potensial

maka:

Random Forest menang

karena:

Recall 94%



----------------------------------
# Champion Model Selection
----------------------------------

## Evaluation Summary

Tiga model dibandingkan:

- Logistic Regression
- Random Forest
- XGBoost

## Result

XGBoost menghasilkan ROC AUC tertinggi sebesar 0.9514.

Walaupun Recall lebih rendah dibanding Random Forest, model menghasilkan Precision yang jauh lebih baik.

## Business Interpretation

Model XGBoost lebih selektif dalam memilih calon nasabah potensial sehingga dapat mengurangi biaya kampanye yang tidak efektif.

## Decision

XGBoost dipilih sebagai Champion Model untuk proses hyperparameter tuning dan explainability.


## Hyperparameter Tuning Strategy

Awalnya direncanakan menggunakan:

- 20 parameter combinations
- 5-fold cross validation

Namun karena keterbatasan resource lokal selama pengembangan, proses tuning disesuaikan menjadi:

- 10 parameter combinations
- 3-fold cross validation

Pendekatan ini tetap mampu memberikan evaluasi parameter yang memadai dengan waktu komputasi yang lebih efisien.


## Leakage Feature Assessment

Berdasarkan dokumentasi resmi dataset Bank Marketing, fitur:

duration

merupakan durasi percakapan telemarketing yang hanya diketahui setelah panggilan selesai dilakukan.

Karena tujuan model adalah memprediksi kemungkinan subscription sebelum telemarketing dilakukan, fitur tersebut tidak tersedia pada saat prediksi dilakukan.

### Risk

Penggunaan duration dapat menyebabkan data leakage karena model memperoleh informasi yang secara operasional tidak tersedia ketika keputusan bisnis dibuat.

### Alternative Approaches

Pendekatan yang dipertimbangkan:

1. Benchmark Model (with duration)
2. Production Model (without duration)

### Final Decision

Fitur duration dihapus sebelum proses tuning dan pemilihan model final dilakukan. Pendekatan ini menghasilkan model yang lebih realistis dan siap untuk deployment.


## Production Model Verification

Dilakukan verifikasi sebelum proses hyperparameter tuning.

Hasil verifikasi:

- Duration Exists: False
- Duration Exists In X_train: False
- Duration Exists In X_test: False

Keputusan ini memastikan bahwa model tidak menggunakan informasi yang tidak tersedia pada saat prediksi dilakukan.

Model yang dihasilkan merepresentasikan kondisi implementasi nyata dan siap untuk proses deployment.


# Threshold Optimization

## Objective

Menentukan threshold prediksi yang paling sesuai dengan tujuan bisnis.

Default threshold pada model klasifikasi adalah 0.50.

Namun threshold tersebut belum tentu optimal untuk kasus marketing campaign.

## Result

| Threshold | Precision | Recall | F1 |
|------------|-----------:|--------:|--------:|
| 0.10 | 0.341 | 0.691 | 0.456 |
| 0.20 | 0.485 | 0.566 | 0.522 |
| 0.30 | 0.606 | 0.307 | 0.408 |
| 0.40 | 0.715 | 0.184 | 0.293 |
| 0.50 | 0.795 | 0.109 | 0.191 |

## Business Interpretation

Threshold 0.20 memberikan keseimbangan terbaik antara precision dan recall.

Model mampu mengidentifikasi lebih dari separuh calon nasabah potensial tanpa menghasilkan terlalu banyak false positive.

## Final Decision

Threshold produksi ditetapkan pada:

Threshold = 0.20



--------------------------------
# SHAP Explainability
--------------------------------

## Objective

Memahami faktor-faktor yang paling mempengaruhi prediksi subscription deposito.

## Method

Menggunakan SHAP TreeExplainer pada model XGBoost hasil tuning.

## Top Features

1. nr.employed
2. emp.var.rate
3. cons.conf.idx
4. contact_cellular
5. euribor3m
6. pdays
7. cons.price.idx
8. month_oct
9. poutcome_success
10. campaign




-----------------------
## Business Insights
-----------------------


### Economic Condition Matters

Fitur ekonomi makro seperti nr.employed, emp.var.rate, dan euribor3m menjadi faktor dominan.

Hal ini menunjukkan bahwa keberhasilan kampanye deposito sangat dipengaruhi kondisi ekonomi.

### Cellular Contact Is More Effective

Kontak melalui perangkat seluler memberikan kontribusi positif terhadap peluang subscription.

### Previous Campaign Success Matters

Nasabah yang pernah berhasil dikonversi pada kampanye sebelumnya memiliki peluang lebih tinggi untuk kembali berlangganan.

### Excessive Contact Reduces Effectiveness

Jumlah kontak yang terlalu banyak cenderung memberikan dampak negatif terhadap conversion.

### Seasonal Effect

Bulan Oktober menunjukkan kontribusi positif yang signifikan terhadap keberhasilan subscription.



---------------------------------
## Business Impact Evaluation
---------------------------------


## Findings

Model XGBoost terbaik menggunakan threshold produksi sebesar 0.20.

Pada threshold tersebut diperoleh:

## Metric	Value

Precision	48.52%
Recall	56.57%
F1 Score	52.24%

Model merekomendasikan 1082 nasabah untuk dihubungi dari total 8236 nasabah pada data pengujian.

Dari 1082 nasabah tersebut, sebanyak 525 nasabah benar-benar melakukan subscription.

Coverage model terhadap seluruh subscriber potensial mencapai 56.57%.

Selain itu model mampu mengurangi jumlah target campaign sebesar 86.86% dibandingkan strategi menghubungi seluruh nasabah.

## Business Interpretation

Implementasi model memungkinkan tim marketing memfokuskan sumber daya pada kelompok nasabah yang memiliki probabilitas subscribe lebih tinggi.

Meskipun model belum mampu menemukan seluruh subscriber potensial, model berhasil mengurangi beban campaign secara signifikan sambil tetap mempertahankan tingkat coverage yang memadai.

## Decision

Model layak digunakan sebagai decision support system untuk prioritas campaign marketing.

Threshold produksi ditetapkan pada nilai 0.20 karena memberikan keseimbangan terbaik antara precision dan recall sesuai tujuan bisnis untuk memaksimalkan jumlah subscriber yang berhasil ditemukan.



----------------------
# Model Export
----------------------


## Objective

Menyimpan model final hasil tuning agar dapat digunakan kembali tanpa proses training ulang.

## Output

models/final_model.pkl

## Verification

Model berhasil dimuat kembali menggunakan joblib dan menghasilkan prediksi yang konsisten.

## Decision

Model siap digunakan pada tahap deployment dan web application.



---------------------------
# Web Application Design
---------------------------

## Objective

Menyediakan dashboard interaktif yang memungkinkan user melakukan prediksi peluang subscription deposito.

## Input

### Customer Profile

- age
- job
- marital
- education
- default
- housing
- loan

### Campaign Information

- contact
- month
- day_of_week
- campaign
- pdays
- previous
- poutcome

### Economic Indicators

- emp.var.rate
- cons.price.idx
- cons.conf.idx
- euribor3m
- nr.employed

## Output

- Probability Subscription
- Recommendation
- Threshold Decision
- Business Recommendation

## Production Threshold

0.20

---------------------
# Web Application
---------------------


## Objective

Menyediakan antarmuka bagi pengguna bisnis untuk melakukan prediksi customer subscription tanpa perlu menjalankan notebook atau kode Python.

## Business Perspective

Model harus dapat digunakan oleh tim marketing untuk melakukan seleksi calon nasabah yang layak dihubungi.

## Data Perspective

Pipeline preprocessing dan model harus tetap konsisten dengan proses training agar tidak terjadi training-serving skew.

## Methodology

- Streamlit
- XGBoost
- Threshold Based Classification
- Config Driven Deployment

## Findings

Model dapat digunakan untuk melakukan prediksi individual customer dengan probabilitas subscription.

## Decision

Dibangun web application menggunakan Streamlit dengan threshold produksi 0.20.




---------------------------------------
# Deployment Dependency Management
---------------------------------------

## Objective

Menyiapkan dependency minimal yang diperlukan untuk menjalankan model dan web application.

## Business Perspective

Mengurangi ukuran deployment dan mempercepat proses build.

## Data Perspective

Memastikan environment inference identik dengan environment training.

## Findings

Environment development mengandung lebih dari 100 package.

Namun hanya sebagian kecil yang digunakan untuk:

- Data Processing
- Machine Learning
- Explainability
- Web Application

## Decision

Menggunakan minimal requirements.txt untuk deployment production.