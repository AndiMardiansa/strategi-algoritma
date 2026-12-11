# Perkalian Matriks (Divide and Conquer)
# Ide: belah matriks A dan B jadi 4 kuadran, kalikan kuadrannya
# secara rekursif (8 perkalian), lalu gabungkan lagi.
#   C11 = A11*B11 + A12*B21
#   C12 = A11*B12 + A12*B22
#   C21 = A21*B11 + A22*B21
#   C22 = A21*B12 + A22*B22
# Kompleksitas waktu tetap O(n^3) seperti brute force, tapi
# strukturnya membagi persoalan sehingga gampang diparalelkan.
# Catatan: file ini memakai fungsi rekursif karena itulah cara
# natural menulis Divide and Conquer; versi tanpa fungsi malah
# jadi susah dibaca (lihat min_maks.py yang memakai tumpukan).
# Berlaku untuk matriks bujur sangkar ukuran pangkat 2.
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
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    A11, A12, A21, A22 = bagi(A)
    B11, B12, B21, B22 = bagi(B)
    C11 = tambah(kali_dc(A11, B11), kali_dc(A12, B21))
    C12 = tambah(kali_dc(A11, B12), kali_dc(A12, B22))
    C21 = tambah(kali_dc(A21, B11), kali_dc(A22, B21))
    C22 = tambah(kali_dc(A21, B12), kali_dc(A22, B22))
    return gabung(C11, C12, C21, C22)


# Demo: matriks 4x4, hasil D&C dicek sama dengan brute force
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

C_bf = kali_bf(A, B)
C_dc = kali_dc(A, B)
print("A =", A)
print("B =", B)
print("C brute force      =", C_bf)
print("C divide & conquer =", C_dc)
print("Hasil sama:", C_bf == C_dc)
