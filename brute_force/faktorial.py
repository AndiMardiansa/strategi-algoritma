"""Faktorial (Brute Force / Iteratif)
====================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    faktorial(n):
        hasil = 1
        untuk i = 1 sampai n:
            hasil = hasil * i
        kembalikan hasil

Definisi: n! = 1 x 2 x ... x n, dengan 0! = 1.

Kompleksitas waktu: O(n) -- sebanyak n kali perkalian.
"""


def faktorial(n):
    """Kembalikan n! secara iteratif (n >= 0)."""
    hasil = 1
    for i in range(1, n + 1):
        hasil = hasil * i
    return hasil


if __name__ == "__main__":
    print("5! =", faktorial(5))
    print("0! =", faktorial(0))
