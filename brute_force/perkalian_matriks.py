"""Perkalian Matriks (Brute Force)
==================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma (matriks n x n):
    untuk i = 1 sampai n:
        untuk j = 1 sampai n:
            C[i][j] = 0
            untuk k = 1 sampai n:
                C[i][j] = C[i][j] + A[i][k] * B[k][j]

Setiap elemen C[i][j] dihitung langsung dari definisinya, yaitu
jumlah hasil kali baris ke-i dari A dengan kolom ke-j dari B.

Kompleksitas waktu: O(n^3) -- tiga loop bersarang, masing-masing n kali.
"""


def perkalian_matriks(A, B):
    """Kembalikan hasil kali dua matriks bujur sangkar A dan B."""
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            total = 0
            for k in range(n):
                total += A[i][k] * B[k][j]
            C[i][j] = total
    return C


if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    C = perkalian_matriks(A, B)
    print("A =", A)
    print("B =", B)
    print("C = A x B =", C)
