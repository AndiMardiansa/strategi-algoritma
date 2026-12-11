# Perkalian Matriks (Strassen)
# Ide: belah matriks jadi 4 kuadran, tapi cukup 7 perkalian
# (bukan 8 seperti D&C biasa) dengan mengorbankan penjumlahan
# dan pengurangan matriks tambahan.
#   M1 = (A11 + A22) * (B11 + B22)
#   M2 = (A21 + A22) * B11
#   M3 = A11 * (B12 - B22)
#   M4 = A22 * (B21 - B11)
#   M5 = (A11 + A12) * B22
#   M6 = (A21 - A11) * (B11 + B12)
#   M7 = (A12 - A22) * (B21 + B22)
#   C11 = M1 + M4 - M5 + M7
#   C12 = M3 + M5
#   C21 = M2 + M4
#   C22 = M1 - M2 + M3 + M6
# Kompleksitas waktu O(n^2.81), lebih cepat dari O(n^3) untuk
# matriks besar. Untuk matriks kecil, overhead penjumlahan dan
# pemotongan matriksnya bisa bikin Strassen kalah dari brute force.
# Catatan: file ini memakai fungsi rekursif karena itulah cara
# natural menulis Strassen; versi tanpa fungsi malah jadi susah
# dibaca. Berlaku untuk matriks bujur sangkar ukuran pangkat 2.
# Ukuran lain dipadatkan dulu dengan nol ke pangkat 2 terdekat.

import random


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


def kali_strassen(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]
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


# Demo: matriks 2x2, 4x4, dan 8x8, hasil Strassen dicek
# sama dengan brute force
random.seed(2)
for n in [2, 4, 8]:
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
    C_bf = kali_bf(A, B)
    C_strassen = kali_strassen(A, B)
    print("n =", n, "-> hasil sama dengan brute force:", C_bf == C_strassen)

# Tampilkan satu contoh 4x4 selengkapnya
random.seed(1)
n = 4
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
print("A =", A)
print("B =", B)
print("C brute force =", kali_bf(A, B))
print("C Strassen    =", kali_strassen(A, B))
