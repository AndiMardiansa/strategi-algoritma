"""Pangkat (Brute Force)
=======================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    pangkat(a, n):
        hasil = 1
        untuk i = 1 sampai n:
            hasil = hasil * a
        kembalikan hasil

Ide brute force: kalikan a sebanyak n kali secara berurutan.
(Versi yang lebih cepat memakai divide and conquer / exponentiation
by squaring, tetapi di sini kita memakai cara brute force sesuai materi.)

Kompleksitas waktu: O(n) -- sebanyak n kali perkalian.
"""


def pangkat(a, n):
    """Kembalikan a**n dengan perkalian berulang (n >= 0)."""
    hasil = 1
    for _ in range(n):
        hasil = hasil * a
    return hasil


if __name__ == "__main__":
    print("2**10 =", pangkat(2, 10))
    print("3**4  =", pangkat(3, 4))
    print("5**0  =", pangkat(5, 0))
