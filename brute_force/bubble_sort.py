"""Bubble Sort (Brute Force)
===========================
Materi: Strategi Algoritma (IF2211) - Brute Force

Pseudocode slide:
    BubbleSort(s, n):
        untuk i = 1 sampai n-1:
            untuk k = n sampai i+1 (turun):
                jika s[k] < s[k-1] maka tukar s[k] dengan s[k-1]

Di sini ditulis dalam bentuk yang setara dan lebih umum dipakai:
bandingkan s[k] dan s[k+1], tukar jika s[k] > s[k+1]; lakukan
sebanyak n-1 pass sehingga elemen terbesar "menggelembung" ke akhir.

Kompleksitas waktu: O(n^2) -- dua loop bersarang.
Jumlah perbandingan: n(n-1)/2.
"""


def bubble_sort(s):
    """Urutkan list s secara menaik (in-place) dan kembalikan s."""
    n = len(s)
    for i in range(n - 1):
        for k in range(n - 1 - i):
            if s[k] > s[k + 1]:
                s[k], s[k + 1] = s[k + 1], s[k]
    return s


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print("Sebelum:", data)
    print("Sesudah:", bubble_sort(data[:]))
