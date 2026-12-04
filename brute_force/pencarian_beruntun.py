"""Pencarian Beruntun / Sequential Search (Brute Force)
========================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    SequentialSearch(a, n, x):
        i = 1
        selama i <= n dan a[i] != x:
            i = i + 1
        jika i <= n maka kembalikan i
        jika tidak kembalikan -1

Ide brute force: bandingkan x dengan tiap elemen dari awal sampai
ketemu, atau sampai seluruh larik habis diperiksa.

Kompleksitas waktu:
    - Kasus terbaik: O(1)  (x ada di elemen pertama)
    - Kasus rata-rata: O(n)
    - Kasus terburuk: O(n) (x tidak ada / ada di elemen terakhir)
"""


def pencarian_beruntun(a, x):
    """Kembalikan indeks 0-based dari x di dalam a, atau -1 jika tidak ada."""
    for i in range(len(a)):
        if a[i] == x:
            return i
    return -1


if __name__ == "__main__":
    data = [4, 12, 23, 9, 21]
    print("Data:", data)
    print("Cari 23  -> indeks:", pencarian_beruntun(data, 23))
    print("Cari 99  -> indeks:", pencarian_beruntun(data, 99))
