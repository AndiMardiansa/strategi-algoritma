"""Cari Elemen Terbesar (Brute Force)
=====================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    CariElemenTerbesar(a, n):
        maks = a[0]
        untuk i = 2 sampai n:
            jika a[i] > maks maka maks = a[i]
        kembalikan maks

Ide brute force: bandingkan elemen maksimum sejauh ini dengan setiap
elemen berikutnya satu per satu, tanpa memanfaatkan struktur data apa pun.

Kompleksitas waktu: O(n) -- satu kali lintasan atas n elemen.
Kompleksitas ruang: O(1).
"""


def cari_elemen_terbesar(a):
    """Kembalikan elemen terbesar dari list a (a tidak boleh kosong)."""
    maks = a[0]
    for i in range(1, len(a)):
        if a[i] > maks:
            maks = a[i]
    return maks


if __name__ == "__main__":
    data = [4, 12, 23, 9, 21, 1, 35, 2, 24, 11]
    print("Data:", data)
    print("Elemen terbesar:", cari_elemen_terbesar(data))
