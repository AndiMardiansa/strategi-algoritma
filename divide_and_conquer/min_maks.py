"""
Persoalan MinMaks — Mencari nilai minimum dan maksimum sekaligus
dalam sebuah larik (array).

Materi : Strategi Algoritma (IF2211) — Divide and Conquer
Sumber : Slide Rinaldi Munir, ITB

Persoalan:
    Diberikan larik a[0..n-1] yang berisi n bilangan. Tentukan nilai
    minimum dan nilai maksimum dari larik tersebut.

Ide Divide and Conquer:
    - Divide   : Bagi larik menjadi dua bagian yang berukuran
                 kira-kira sama (di titik tengah).
    - Conquer  : Selesaikan persoalan min-maks secara rekursif pada
                 tiap bagian. Basis rekursi: larik 1 elemen
                 (min = maks = elemen itu) dan larik 2 elemen
                 (bandingkan keduanya sekali).
    - Combine  : Gabungkan hasil kedua bagian:
                 min = min(min1, min2) dan maks = maks(maks1, maks2).

Kompleksitas waktu:
    - Brute force (MinMaks1) : T(n) = 2n - 2 perbandingan.
      Setiap elemen (selain elemen pertama) dibandingkan dengan min
      sementara DAN dengan maks sementara.
    - Divide and Conquer (MinMaks2) : T(n) = 3n/2 - 2 perbandingan
      (untuk n pangkat 2). Setiap tingkat rekursi menghemat
      perbandingan karena nilai min dan maks suatu bagian sudah
      diketahui bersamaan, sehingga combine hanya butuh 2
      perbandingan untuk dua bagian (1 untuk min, 1 untuk maks).

Kedua fungsi di bawah mengembalikan tuple (minimum, maksimum, jumlah_perbandingan).
"""

from typing import List, Tuple


def min_maks_bruteforce(a: List[int]) -> Tuple[int, int, int]:
    """
    MinMaks1 (brute force) dari slide.

    Asumsikan elemen pertama sebagai min dan maks sementara, lalu
    bandingkan tiap elemen berikutnya dengan min sementara dan maks
    sementara.

    Parameter:
        a: larik bilangan (tidak boleh kosong).

    Mengembalikan:
        (minimum, maksimum, jumlah_perbandingan).

    Kompleksitas waktu: O(n), tepatnya 2n - 2 perbandingan.
    """
    if not a:
        raise ValueError("Larik tidak boleh kosong.")

    minimum = a[0]
    maksimum = a[0]
    jumlah_perbandingan = 0

    for elemen in a[1:]:
        jumlah_perbandingan += 1
        if elemen < minimum:
            minimum = elemen
        jumlah_perbandingan += 1
        if elemen > maksimum:
            maksimum = elemen

    return minimum, maksimum, jumlah_perbandingan


def min_maks_dc(a: List[int]) -> Tuple[int, int, int]:
    """
    MinMaks2 (divide and conquer) dari slide.

    Rekursif:
        - Larik 1 elemen : min = maks = elemen itu.
        - Larik 2 elemen : bandingkan keduanya sekali.
        - Larik > 2 elemen : bagi dua di tengah, selesaikan rekursif
          tiap bagian, lalu combine (min dari min kedua bagian,
          maks dari maks kedua bagian).

    Parameter:
        a: larik bilangan (tidak boleh kosong).

    Mengembalikan:
        (minimum, maksimum, jumlah_perbandingan).

    Kompleksitas waktu: O(n), tepatnya 3n/2 - 2 perbandingan
    (untuk n pangkat 2) — lebih sedikit daripada brute force.
    """
    if not a:
        raise ValueError("Larik tidak boleh kosong.")

    return _min_maks_dc_rekursif(a, 0, len(a) - 1)


def _min_maks_dc_rekursif(a: List[int], i: int, j: int) -> Tuple[int, int, int]:
    """Fungsi bantu rekursif untuk min_maks_dc pada sub-larik a[i..j]."""
    # Basis 1: satu elemen -> min = maks = elemen itu (0 perbandingan).
    if i == j:
        return a[i], a[i], 0

    # Basis 2: dua elemen -> bandingkan keduanya sekali (1 perbandingan).
    if i == j - 1:
        if a[i] < a[j]:
            return a[i], a[j], 1
        return a[j], a[i], 1

    # Divide: bagi larik menjadi dua bagian di titik tengah.
    k = (i + j) // 2

    # Conquer: selesaikan tiap bagian secara rekursif.
    min1, maks1, banding1 = _min_maks_dc_rekursif(a, i, k)
    min2, maks2, banding2 = _min_maks_dc_rekursif(a, k + 1, j)

    # Combine: min dari min kedua bagian, maks dari maks kedua bagian
    # (2 perbandingan).
    minimum = min1 if min1 < min2 else min2
    maksimum = maks1 if maks1 > maks2 else maks2

    return minimum, maksimum, banding1 + banding2 + 2


if __name__ == "__main__":
    # Contoh 1 slide: [4, 12, 23, 9, 21, 1, 35, 2] -> min = 1, maks = 35
    contoh1 = [4, 12, 23, 9, 21, 1, 35, 2]
    print("Contoh 1:", contoh1)
    mn, mx, b = min_maks_bruteforce(contoh1)
    print(f"  Brute force (MinMaks1) : min = {mn}, maks = {mx}, "
          f"perbandingan = {b} (2n-2 = {2 * len(contoh1) - 2})")
    mn, mx, b = min_maks_dc(contoh1)
    print(f"  Divide & Conquer (MinMaks2): min = {mn}, maks = {mx}, "
          f"perbandingan = {b} (3n/2-2 = {int(3 * len(contoh1) / 2) - 2})")

    # Contoh 2 slide: [4, 12, 23, 9, 21, 1, 35, 2, 24] -> min = 1, maks = 35
    contoh2 = [4, 12, 23, 9, 21, 1, 35, 2, 24]
    print("\nContoh 2:", contoh2)
    mn, mx, b = min_maks_bruteforce(contoh2)
    print(f"  Brute force (MinMaks1) : min = {mn}, maks = {mx}, "
          f"perbandingan = {b}")
    mn, mx, b = min_maks_dc(contoh2)
    print(f"  Divide & Conquer (MinMaks2): min = {mn}, maks = {mx}, "
          f"perbandingan = {b}")

    # Larik 1 elemen.
    tunggal = [7]
    print("\nLarik 1 elemen:", tunggal)
    mn, mx, b = min_maks_bruteforce(tunggal)
    print(f"  Brute force : min = {mn}, maks = {mx}, perbandingan = {b}")
    mn, mx, b = min_maks_dc(tunggal)
    print(f"  Divide & Conquer : min = {mn}, maks = {mx}, perbandingan = {b}")

    # Larik 2 elemen.
    dua = [5, 9]
    print("\nLarik 2 elemen:", dua)
    mn, mx, b = min_maks_bruteforce(dua)
    print(f"  Brute force : min = {mn}, maks = {mx}, perbandingan = {b}")
    mn, mx, b = min_maks_dc(dua)
    print(f"  Divide & Conquer : min = {mn}, maks = {mx}, perbandingan = {b}")
