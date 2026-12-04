"""Selection Sort (Brute Force)
=============================
Materi: Strategi Algoritma (IF2211) - Brute Force

Pseudocode slide:
    SelectionSort(s, n):
        untuk i = 1 sampai n-1:
            min = i
            untuk j = i+1 sampai n:
                jika s[j] < s[min] maka min = j
            tukar s[i] dengan s[min]

Ide: pada setiap pass, cari elemen terkecil di bagian yang belum
terurut (s[i..n]) lalu letakkan di posisi i.

Kompleksitas waktu: O(n^2) -- selalu, karena kedua loop selalu
berjalan penuh (tidak peduli data sudah terurut atau belum).
Jumlah perbandingan: n(n-1)/2.
"""


def selection_sort(s):
    """Urutkan list s secara menaik (in-place) dan kembalikan s."""
    n = len(s)
    for i in range(n - 1):
        indeks_min = i
        for j in range(i + 1, n):
            if s[j] < s[indeks_min]:
                indeks_min = j
        s[i], s[indeks_min] = s[indeks_min], s[i]
    return s


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print("Sebelum:", data)
    print("Sesudah:", selection_sort(data[:]))
