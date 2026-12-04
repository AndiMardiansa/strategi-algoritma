"""Uji Bilangan Prima (Brute Force)
==================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Versi slide (brute force murni):
    IsPrima(n):
        untuk i = 2 sampai n-1:
            jika n habis dibagi i maka kembalikan False
        kembalikan True
    Kompleksitas waktu: O(n).

Versi perbaikan:
    Cukup membagi n dengan 2..akar(n). Alasannya: jika n komposit,
    n = p*q dengan p <= q, maka p <= akar(n). Jadi bila tidak ada
    pembagi sampai akar(n), n pasti prima. Selain itu n < 2
    jelas bukan prima.
    Kompleksitas waktu: O(akar n).
"""


def is_prima_slide(n):
    """Uji prima versi slide: bagi n dengan 2..n-1. O(n)."""
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def is_prima(n):
    """Uji prima versi perbaikan: cukup bagi sampai akar(n). O(akar n)."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


if __name__ == "__main__":
    for n in [29, 30, 97, 1, 2]:
        print(f"{n}: versi slide = {is_prima_slide(n)}, "
              f"versi perbaikan = {is_prima(n)}")
