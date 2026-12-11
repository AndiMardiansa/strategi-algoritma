# Uji Perkalian Matriks: Brute Force vs Divide and Conquer vs Strassen
# Ukuran matriks diuji kelipatan sepuluh: n = 10, 20, 40, 80,
# 160, 320. Diukur waktu jalan, lalu dibuat grafik
# perbandingannya.
# Brute force: tiga loop bersarang, O(n^3).
# Divide and Conquer: belah jadi kuadran, 8 perkalian rekursif,
# O(n^3) dengan konstanta lebih besar.
# Strassen: belah jadi kuadran, cukup 7 perkalian rekursif,
# O(n^2.81). Untuk matriks kecil, overhead penjumlahan dan
# pemotongannya bisa bikin Strassen kalah dari brute force.
# Kode perkaliannya sama dengan divide_and_conquer/
# perkalian_matriks_dc.py dan strassen.py, ditambah ambang batas
# 64: blok yang ukurannya 64 ke bawah dikerjakan brute force
# saja, supaya overhead pemotongan tidak mendominasi waktu.
# Matriks dipadatkan dulu dengan nol ke pangkat 2 terdekat
# (10 -> 16, 20 -> 32, 40 -> 64, 80 -> 128, 160 -> 256,
# 320 -> 512), lalu hasilnya dipotong lagi ke ukuran asal.
# Waktu diukur 3 kali (n <= 80) atau 1 kali (n > 80) dan
# diambil yang tercepat.

import os
import random
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = os.path.dirname(os.path.abspath(__file__))
random.seed(3)

AMBANG = 64


def tambah(A, B):
    n = len(A)
    C = []
    for i in range(n):
        baris = []
        for j in range(n):
            baris.append(A[i][j] + B[i][j])
        C.append(baris)
    return C


def kurang(A, B):
    n = len(A)
    C = []
    for i in range(n):
        baris = []
        for j in range(n):
            baris.append(A[i][j] - B[i][j])
        C.append(baris)
    return C


def bagi(A):
    n = len(A)
    tengah = n // 2
    A11 = []
    A12 = []
    A21 = []
    A22 = []
    for i in range(tengah):
        baris11 = []
        baris12 = []
        for j in range(tengah):
            baris11.append(A[i][j])
            baris12.append(A[i][j + tengah])
        A11.append(baris11)
        A12.append(baris12)
    for i in range(tengah, n):
        baris21 = []
        baris22 = []
        for j in range(tengah):
            baris21.append(A[i][j])
            baris22.append(A[i][j + tengah])
        A21.append(baris21)
        A22.append(baris22)
    return A11, A12, A21, A22


def gabung(C11, C12, C21, C22):
    n = len(C11) * 2
    tengah = n // 2
    C = []
    for i in range(tengah):
        baris = []
        for j in range(tengah):
            baris.append(C11[i][j])
        for j in range(tengah):
            baris.append(C12[i][j])
        C.append(baris)
    for i in range(tengah):
        baris = []
        for j in range(tengah):
            baris.append(C21[i][j])
        for j in range(tengah):
            baris.append(C22[i][j])
        C.append(baris)
    return C


def kali_bf(A, B):
    n = len(A)
    C = []
    for i in range(n):
        baris = []
        for j in range(n):
            baris.append(0)
        C.append(baris)
    for i in range(n):
        for j in range(n):
            total = 0
            for k in range(n):
                total = total + A[i][k] * B[k][j]
            C[i][j] = total
    return C


def kali_dc(A, B):
    n = len(A)
    if n <= AMBANG:
        return kali_bf(A, B)
    A11, A12, A21, A22 = bagi(A)
    B11, B12, B21, B22 = bagi(B)
    C11 = tambah(kali_dc(A11, B11), kali_dc(A12, B21))
    C12 = tambah(kali_dc(A11, B12), kali_dc(A12, B22))
    C21 = tambah(kali_dc(A21, B11), kali_dc(A22, B21))
    C22 = tambah(kali_dc(A21, B12), kali_dc(A22, B22))
    return gabung(C11, C12, C21, C22)


def kali_strassen(A, B):
    n = len(A)
    if n <= AMBANG:
        return kali_bf(A, B)
    A11, A12, A21, A22 = bagi(A)
    B11, B12, B21, B22 = bagi(B)
    M1 = kali_strassen(tambah(A11, A22), tambah(B11, B22))
    M2 = kali_strassen(tambah(A21, A22), B11)
    M3 = kali_strassen(A11, kurang(B12, B22))
    M4 = kali_strassen(A22, kurang(B21, B11))
    M5 = kali_strassen(tambah(A11, A12), B22)
    M6 = kali_strassen(kurang(A21, A11), tambah(B11, B12))
    M7 = kali_strassen(kurang(A12, A22), tambah(B21, B22))
    C11 = tambah(kurang(tambah(M1, M4), M5), M7)
    C12 = tambah(M3, M5)
    C21 = tambah(M2, M4)
    C22 = tambah(kurang(tambah(M1, M3), M2), M6)
    return gabung(C11, C12, C21, C22)


def padatkan(A, m):
    n = len(A)
    B = []
    for i in range(m):
        baris = []
        for j in range(m):
            if i < n and j < n:
                baris.append(A[i][j])
            else:
                baris.append(0)
        B.append(baris)
    return B


def potong(C, n):
    hasil = []
    for i in range(n):
        baris = []
        for j in range(n):
            baris.append(C[i][j])
        hasil.append(baris)
    return hasil


ukuran = [10, 20, 40, 80, 160, 320]

hasil_n = []
hasil_waktu_bf = []
hasil_waktu_dc = []
hasil_waktu_strassen = []

for n in ukuran:
    A = []
    B = []
    for i in range(n):
        baris_a = []
        baris_b = []
        for j in range(n):
            baris_a.append(random.randint(0, 9))
            baris_b.append(random.randint(0, 9))
        A.append(baris_a)
        B.append(baris_b)

    m = 1
    while m < n:
        m = m * 2
    A_pad = padatkan(A, m)
    B_pad = padatkan(B, m)

    ulang = 3
    if n > 80:
        ulang = 1

    waktu_bf = None
    C_bf = None
    for r in range(ulang):
        mulai = time.perf_counter()
        C = kali_bf(A, B)
        selesai = time.perf_counter()
        if waktu_bf is None or selesai - mulai < waktu_bf:
            waktu_bf = selesai - mulai
            C_bf = C

    waktu_dc = None
    C_dc = None
    for r in range(ulang):
        mulai = time.perf_counter()
        C = potong(kali_dc(A_pad, B_pad), n)
        selesai = time.perf_counter()
        if waktu_dc is None or selesai - mulai < waktu_dc:
            waktu_dc = selesai - mulai
            C_dc = C

    waktu_strassen = None
    C_strassen = None
    for r in range(ulang):
        mulai = time.perf_counter()
        C = potong(kali_strassen(A_pad, B_pad), n)
        selesai = time.perf_counter()
        if waktu_strassen is None or selesai - mulai < waktu_strassen:
            waktu_strassen = selesai - mulai
            C_strassen = C

    print("n =", n, "(pad ke", str(m) + ")", "| BF:", round(waktu_bf, 4),
          "detik | D&C:", round(waktu_dc, 4), "detik | Strassen:",
          round(waktu_strassen, 4), "detik | hasil sama:",
          C_bf == C_dc == C_strassen)
    hasil_n.append(n)
    hasil_waktu_bf.append(waktu_bf)
    hasil_waktu_dc.append(waktu_dc)
    hasil_waktu_strassen.append(waktu_strassen)

# Simpan hasil ke CSV
nama_csv = os.path.join(folder, "hasil_matriks.csv")
with open(nama_csv, "w") as f:
    f.write("n,waktu_bf_detik,waktu_dc_detik,waktu_strassen_detik\n")
    for i in range(len(hasil_n)):
        f.write(str(hasil_n[i]) + "," + str(hasil_waktu_bf[i]) + "," +
                str(hasil_waktu_dc[i]) + "," +
                str(hasil_waktu_strassen[i]) + "\n")
print("CSV tersimpan:", nama_csv)

# Grafik perbandingan (skala log-log karena waktunya tumbuh kubik)
plt.figure(figsize=(10, 6))
plt.plot(hasil_n, hasil_waktu_bf, marker="o", label="Brute Force O(n^3)")
plt.plot(hasil_n, hasil_waktu_dc, marker="s",
         label="Divide and Conquer O(n^3)")
plt.plot(hasil_n, hasil_waktu_strassen, marker="^",
         label="Strassen O(n^2.81)")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Ukuran matriks (n)")
plt.ylabel("Waktu (detik)")
plt.title("Perkalian Matriks: Waktu Brute Force vs Divide and Conquer vs Strassen")
plt.legend()
plt.grid(True)
plt.tight_layout()
nama_grafik = os.path.join(folder, "grafik_matriks.png")
plt.savefig(nama_grafik)
print("Grafik tersimpan:", nama_grafik)
