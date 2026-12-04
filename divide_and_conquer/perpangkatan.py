"""
Perpangkatan a**n dengan Divide and Conquer.

Materi : Strategi Algoritma (IF2211) — Divide and Conquer
Sumber : Slide Rinaldi Munir, ITB

Persoalan:
    Hitung a**n, dengan a bilangan real dan n bilangan bulat >= 0.

Ide Divide and Conquer:
    - Divide   : Bagi persoalan menjadi persoalan yang lebih kecil
                 dengan pangkat setengahnya, yaitu a**(n//2).
    - Conquer  : Hitung a**(n//2) secara rekursif. Basis rekursi:
                 n == 0 -> hasil 1.
    - Combine  : Gabungkan hasilnya:
                   n genap  : a**n = (a**(n/2)) * (a**(n/2))
                   n ganjil : a**n = (a**(n/2)) * (a**(n/2)) * a

Tiga versi di bawah:
    - Exp1 (brute force) : kalikan a sebanyak n kali. O(n).
    - Exp2 (D&C naif)    : memanggil rekursif DUA kali untuk parameter
                           yang sama, sehingga tetap O(n) dan TIDAK
                           mangkus. Perhatikan: pada setiap tingkat,
                           a**(n//2) dihitung dua kali.
    - Exp3 (D&C perbaikan): panggil rekursif SEKALI saja, simpan
                           hasilnya di peubah x, lalu pakai x*x
                           (ditambah *a bila n ganjil). O(log n),
                           jumlah perkalian kira-kira log2(n) sampai
                           2*log2(n) (tergantung banyaknya bit 1
                           pada n).

Semua fungsi mengembalikan tuple (hasil, jumlah_perkalian).
"""

from typing import Tuple


def pangkat_bruteforce(a: int, n: int) -> Tuple[int, int]:
    """
    Exp1 (brute force) dari slide.

    hasil = 1, lalu kalikan dengan a sebanyak n kali.

    Parameter:
        a: basis perpangkatan.
        n: pangkat (bilangan bulat >= 0).

    Mengembalikan:
        (hasil, jumlah_perkalian).

    Kompleksitas waktu: O(n) — tepat n kali perkalian.
    """
    if n < 0:
        raise ValueError("Pangkat n harus >= 0.")

    hasil = 1
    jumlah_perkalian = 0
    for _ in range(n):
        hasil *= a
        jumlah_perkalian += 1

    return hasil, jumlah_perkalian


def pangkat_dc_naif(a: int, n: int) -> Tuple[int, int]:
    """
    Exp2 (divide and conquer naif) dari slide.

    Bila n == 0 kembalikan 1.
    Bila n ganjil kembalikan pangkat(a, n//2) * pangkat(a, n//2) * a.
    Bila n genap kembalikan pangkat(a, n//2) * pangkat(a, n//2).

    PERINGATAN: versi ini TIDAK mangkus. Rekursi dipanggil dua kali
    untuk parameter yang sama (n//2), sehingga subpersoalan yang
    identik dihitung berulang-ulang. Akibatnya jumlah perkalian
    tetap berorde O(n), tidak lebih baik daripada brute force.
    Versi ini dipertahankan di sini hanya sebagai perbandingan.

    Parameter:
        a: basis perpangkatan.
        n: pangkat (bilangan bulat >= 0).

    Mengembalikan:
        (hasil, jumlah_perkalian).

    Kompleksitas waktu: O(n) perkalian (tidak mangkus).
    """
    if n < 0:
        raise ValueError("Pangkat n harus >= 0.")

    if n == 0:
        return 1, 0

    kiri, kali_kiri = pangkat_dc_naif(a, n // 2)
    kanan, kali_kanan = pangkat_dc_naif(a, n // 2)

    if n % 2 == 1:
        # Satu perkalian tambahan untuk a.
        return kiri * kanan * a, kali_kiri + kali_kanan + 2
    return kiri * kanan, kali_kiri + kali_kanan + 1


def pangkat_dc(a: int, n: int) -> Tuple[int, int]:
    """
    Exp3 (divide and conquer perbaikan) dari slide.

    Bila n == 0 kembalikan 1.
    x = pangkat(a, n//2) — dipanggil SEKALI saja, disimpan di peubah x.
    Bila n ganjil kembalikan x * x * a.
    Bila n genap kembalikan x * x.

    Karena subpersoalan hanya diselesaikan sekali per tingkat dan
    kedalaman rekursi adalah log2(n), total perkalian hanya
    kira-kira log2(n) sampai 2*log2(n).

    Parameter:
        a: basis perpangkatan.
        n: pangkat (bilangan bulat >= 0).

    Mengembalikan:
        (hasil, jumlah_perkalian).

    Kompleksitas waktu: O(log n) perkalian.
    """
    if n < 0:
        raise ValueError("Pangkat n harus >= 0.")

    if n == 0:
        return 1, 0

    # Conquer: selesaikan subpersoalan a**(n//2) sekali saja.
    x, jumlah_perkalian = pangkat_dc(a, n // 2)

    # Combine: gabungkan x dengan dirinya sendiri.
    if n % 2 == 1:
        return x * x * a, jumlah_perkalian + 2
    return x * x, jumlah_perkalian + 1


if __name__ == "__main__":
    # Contoh 3 slide: 3**16 = 43046721 untuk ketiga fungsi.
    print("Contoh 3 slide: 3**16")
    hasil, kali = pangkat_bruteforce(3, 16)
    print(f"  Exp1 brute force : 3**16 = {hasil}, perkalian = {kali}")
    hasil, kali = pangkat_dc_naif(3, 16)
    print(f"  Exp2 D&C naif   : 3**16 = {hasil}, perkalian = {kali}")
    hasil, kali = pangkat_dc(3, 16)
    print(f"  Exp3 D&C        : 3**16 = {hasil}, perkalian = {kali} "
          f"(orde log2(16) = 4, jauh lebih sedikit dari 16)")

    # Demo tambahan: 2**10 = 1024 dan 5**0 = 1.
    print("\nDemo tambahan: 2**10")
    for nama, fungsi in [("Exp1", pangkat_bruteforce),
                         ("Exp2", pangkat_dc_naif),
                         ("Exp3", pangkat_dc)]:
        hasil, kali = fungsi(2, 10)
        print(f"  {nama} : 2**10 = {hasil}, perkalian = {kali}")

    print("\nDemo tambahan: 5**0")
    for nama, fungsi in [("Exp1", pangkat_bruteforce),
                         ("Exp2", pangkat_dc_naif),
                         ("Exp3", pangkat_dc)]:
        hasil, kali = fungsi(5, 0)
        print(f"  {nama} : 5**0 = {hasil}, perkalian = {kali}")
