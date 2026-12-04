"""Pencocokan String Brute Force (Brute Force String Matching)
===============================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    Sejajarkan pattern P di awal teks T, bandingkan karakter
    demi karakter dari kiri ke kanan. Jika ada yang tidak cocok,
    geser pattern 1 karakter ke kanan dan ulangi. Berhenti jika
    pattern cocok seluruhnya, atau pattern sudah melewati ujung teks.

Kembalikan indeks 0-based kecocokan pertama, atau -1 jika tidak ada.

Kompleksitas waktu: O(mn) -- m = panjang pattern, n = panjang teks.
Kasus terburuk terjadi bila hampir semua karakter cocok di setiap
posisi geseran (mis. T = "aaa...a", P = "aa...ab").
"""


def pencocokan_string(teks, pola):
    """Kembalikan indeks 0-based kecocokan pertama pola di teks, atau -1."""
    n = len(teks)
    m = len(pola)
    for i in range(n - m + 1):
        j = 0
        while j < m and teks[i + j] == pola[j]:
            j += 1
        if j == m:
            return i
    return -1


if __name__ == "__main__":
    print(pencocokan_string("NOBODY NOTICED HIM", "NOT"))          # 7
    print(pencocokan_string("10010101001011110101010001", "001011"))  # 8
    print(pencocokan_string("NOBODY NOTICED HIM", "XYZ"))          # -1
