"""
PRAKTIKUM 2: DATA WRANGLING (Pertemuan 6)
Mata Kuliah: Data Science
Program Studi: S1 Teknik Informatika - Universitas Muhammadiyah Cirebon
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler

print("=" * 65)
print("1. MEMUAT DATA DAN INSPEKSI AWAL")
print("=" * 65)
df = pd.read_csv('titanic.csv')
print("--- 5 Baris Pertama Data Titanic (head) ---")
print(df.head())

print("\n--- Informasi Struktur Data & Tipe Data (info) ---")
df.info()

print("\n--- Jumlah Missing Values per Kolom ---")
print(df.isnull().sum())

print("\n" + "=" * 65)
print("2. MENANGANI MISSING VALUES")
print("=" * 65)
df = df.drop(columns=['deck'])
median_age = df['age'].median()
df['age'] = df['age'].fillna(median_age)
mode_embarked = df['embarked'].mode()[0]
df['embarked'] = df['embarked'].fillna(mode_embarked)

print(f"Median Age yang digunakan : {median_age}")
print(f"Modus Embarked yang dipakai: {mode_embarked}")
print("\n--- Cek Missing Values Setelah Penanganan ---")
print(df.isnull().sum())

print("\n" + "=" * 65)
print("3. MENDETEKSI DAN MENANGANI OUTLIER (IQR CAPPING)")
print("=" * 65)
Q1 = df['fare'].quantile(0.25)
Q3 = df['fare'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"Q1: {Q1:.4f}, Q3: {Q3:.4f}, IQR: {IQR:.4f}")
print(f"Batas Bawah: {lower_bound:.4f}, Batas Atas: {upper_bound:.4f}")

outliers = ((df['fare'] < lower_bound) | (df['fare'] > upper_bound)).sum()
print(f"Jumlah outlier pada kolom 'fare': {outliers} baris")

df['fare'] = np.where(df['fare'] > upper_bound, upper_bound, df['fare'])
df['fare'] = np.where(df['fare'] < lower_bound, lower_bound, df['fare'])
print(f"Rentang nilai fare setelah capping: {df['fare'].min():.4f} s.d. {df['fare'].max():.4f}")

print("\n" + "=" * 65)
print("4. TRANSFORMASI DATA")
print("=" * 65)
df = pd.get_dummies(df, columns=['sex', 'embarked'], drop_first=True)

scaler = StandardScaler()
df[['age', 'fare']] = scaler.fit_transform(df[['age', 'fare']])

print("--- 5 Baris Pertama Data Setelah Transformasi ---")
print(df.head())

print("\n" + "=" * 65)
print("5. MENYIMPAN DATA BERSIH")
print("=" * 65)
df.to_csv('titanic_clean.csv', index=False)
print("Dataset bersih berhasil disimpan ke 'titanic_clean.csv' (Dimensi: {})".format(df.shape))

print("\n" + "=" * 65)
print("6. JAWABAN PERTANYAAN DAN TUGAS (MODUL)")
print("=" * 65)
df_raw = pd.read_csv('titanic.csv')
total = len(df_raw)
miss_age = df_raw['age'].isnull().sum()
pct = (miss_age / total) * 100
print(f"Tugas 1: Persentase missing values pada kolom age = {miss_age}/{total} = {pct:.2f}%")

min_max_scaler = MinMaxScaler()
df_raw_capped = df_raw.copy()
df_raw_capped['fare'] = np.where(df_raw_capped['fare'] > upper_bound, upper_bound, df_raw_capped['fare'])
fare_minmax = min_max_scaler.fit_transform(df_raw_capped[['fare']])
print(f"\nTugas 2: Normalisasi Min-Max pada 'fare' berhasil dilakukan:")
print(f"         Nilai Min: {fare_minmax.min():.4f}, Max: {fare_minmax.max():.4f}, Mean: {fare_minmax.mean():.4f}")

print("\nTugas 3: Dataset 'titanic_clean.csv' telah disimpan.")
print("         Perubahan: Drop 'deck', imputasi median age, imputasi mode embarked,")
print("         capping outlier fare (IQR), one-hot encoding, dan standarisasi fitur numerik.")
print("=" * 65)
print("PRAKTIKUM 2 SELESAI DENGAN SUKSES!")
print("=" * 65)
