"""
PRAKTIKUM 1: PENGANTAR PYTHON (Pertemuan 5)
Mata Kuliah: Data Science
Program Studi: S1 Teknik Informatika - Universitas Muhammadiyah Cirebon
"""

import sys
import numpy as np
import pandas as pd

print("=" * 60)
print("1. INSTALASI DAN VERIFIKASI")
print("=" * 60)
print("Versi Python :", sys.version)
print("Versi NumPy  :", np.__version__)
print("Versi Pandas :", pd.__version__)

print("\n" + "=" * 60)
print("2. NUMPY DASAR")
print("=" * 60)
arr = np.array([1, 2, 3, 4, 5])
print("Array 1D :", arr)
print("Mean     :", np.mean(arr))
print("Std Dev  :", np.std(arr))

mat = np.array([[1, 2], [3, 4]])
print("\nMatriks 2D:\n", mat)
print("\nTranspose Matriks:\n", mat.T)

print("\n" + "=" * 60)
print("3. PANDAS DASAR (DATASET IRIS)")
print("=" * 60)
df = pd.read_csv('iris.csv')
print("\n--- 5 Baris Pertama (head) ---")
print(df.head())

print("\n--- Informasi DataFrame (info) ---")
df.info()

print("\n--- Statistik Deskriptif (describe) ---")
print(df.describe())

print("\n--- Seleksi Kolom 'SepalLengthCm' ---")
print(df['SepalLengthCm'].head())

print("\n--- Filtering Spesies Setosa ---")
filter_setosa = df['Species'] == 'Iris-setosa'
print(df[filter_setosa].head())

print("\n" + "=" * 60)
print("4. MENYIMPAN HASIL KE CSV")
print("=" * 60)
subset = df[filter_setosa]
subset.to_csv('setosa_subset.csv', index=False)
print("Subset Iris-setosa berhasil disimpan ke 'setosa_subset.csv' (Total: {} baris)".format(len(subset)))

print("\n" + "=" * 60)
print("5. PERTANYAAN DAN TUGAS (MODUL)")
print("=" * 60)
# Tugas 1: Rata-rata sepal_width per spesies
avg_sepal_width = df.groupby('Species')['SepalWidthCm'].mean()
print("Tugas 1 - Rata-rata SepalWidthCm per spesies:")
print(avg_sepal_width)

# Tugas 2: Filter petal_length > 5 dan simpan
df_petal_gt_5 = df[df['PetalLengthCm'] > 5.0]
df_petal_gt_5.to_csv('petal_length_gt_5.csv', index=False)
print("\nTugas 2 - Filter PetalLengthCm > 5.0 berhasil disimpan ke 'petal_length_gt_5.csv' (Total: {} baris)".format(len(df_petal_gt_5)))

# Tugas 3: Array NumPy 10 angka acak normal, mean & std
np.random.seed(42)
random_normal = np.random.normal(loc=0.0, scale=1.0, size=10)
print("\nTugas 3 - Array 10 Angka Acak Distribusi Normal:\n", random_normal)
print("Mean    :", np.mean(random_normal))
print("Std Dev :", np.std(random_normal))

print("\n" + "=" * 60)
print("6. LATIHAN MANDIRI A — NUMPY")
print("=" * 60)
# 1. Ekstrak PetalLengthCm dan PetalWidthCm
petal_arr = df[['PetalLengthCm', 'PetalWidthCm']].values
print("Shape array Petal (Length & Width):", petal_arr.shape)

# 2. Hitung korelasi sederhana dengan np.corrcoef
corr_matrix = np.corrcoef(petal_arr[:, 0], petal_arr[:, 1])
print("Matriks Korelasi:\n", corr_matrix)
print("Nilai Korelasi Pearson: {:.4f}".format(corr_matrix[0, 1]))

# 3. Indeks PetalLengthCm tertinggi dengan np.argmax
max_idx = np.argmax(petal_arr[:, 0])
print("Indeks baris PetalLengthCm tertinggi: {} (Nilai: {} cm)".format(max_idx, petal_arr[max_idx, 0]))

print("\n" + "=" * 60)
print("7. LATIHAN MANDIRI B — PANDAS")
print("=" * 60)
# 1. Filter Versicolor dan PetalLengthCm > 4.5
filter_versicolor = df[(df['Species'] == 'Iris-versicolor') & (df['PetalLengthCm'] > 4.5)]
print("1. Jumlah data Iris-versicolor dengan PetalLengthCm > 4.5:", len(filter_versicolor))
print(filter_versicolor[['Id', 'Species', 'PetalLengthCm', 'PetalWidthCm']].head())

# 2. Kolom baru TotalLength (jumlah 4 fitur numerik)
fitur_numerik = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
df['TotalLength'] = df[fitur_numerik].sum(axis=1)
print("\n2. Kolom baru TotalLength (5 data pertama):")
print(df[['Id', 'Species', 'TotalLength']].head())

# 3. Rata-rata TotalLength per spesies
print("\n3. Rata-rata TotalLength per spesies:")
print(df.groupby('Species')['TotalLength'].mean())

# 4. Urutkan berdasarkan PetalWidthCm secara menurun (5 teratas)
print("\n4. 5 Baris Teratas Diurutkan Berdasarkan PetalWidthCm (Menurun):")
print(df.sort_values(by='PetalWidthCm', ascending=False)[['Id', 'Species', 'PetalWidthCm', 'TotalLength']].head())

print("\n" + "=" * 60)
print("SEMUA KODE SELESAI DIJALANKAN DENGAN SUKSES!")
print("=" * 60)
