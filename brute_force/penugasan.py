"""Persoalan Penugasan (Assignment Problem) - Exhaustive Search
=============================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: 4 orang (a, b, c, d) dan 4 pekerjaan (1, 2, 3, 4).
Matriks biaya C (baris = orang, kolom = pekerjaan):
    C = [[9, 2, 7, 8],
         [6, 4, 3, 7],
         [5, 8, 1, 8],
         [7, 6, 9, 4]]
Setiap orang mengerjakan tepat satu pekerjaan dan setiap pekerjaan
dikerjakan tepat satu orang. Cari penugasan dengan total biaya minimum.

Cara brute force: enumerasi semua permutasi penugasan (4! = 24),
hitung total biaya tiap penugasan, ambil yang minimum.

Kompleksitas waktu: O(n * n!) -- ada n! penugasan, tiap penugasan
butuh O(n) untuk menjumlahkan biaya.
"""


from itertools import permutations


def penugasan(biaya, orang, pekerjaan):
    """Kembalikan (biaya_minimum, penugasan_terbaik).

    penugasan_terbaik: dict orang -> pekerjaan.
    """
    n = len(orang)
    biaya_terbaik = float("inf")
    penugasan_terbaik = None
    for perm in permutations(range(n)):
        total = sum(biaya[i][perm[i]] for i in range(n))
        if total < biaya_terbaik:
            biaya_terbaik = total
            penugasan_terbaik = {orang[i]: pekerjaan[perm[i]]
                                 for i in range(n)}
    return biaya_terbaik, penugasan_terbaik


if __name__ == "__main__":
    C = [[9, 2, 7, 8],
         [6, 4, 3, 7],
         [5, 8, 1, 8],
         [7, 6, 9, 4]]
    orang = ["a", "b", "c", "d"]
    pekerjaan = [1, 2, 3, 4]
    biaya, tugas = penugasan(C, orang, pekerjaan)
    print("Biaya minimum:", biaya)
    for o in orang:
        print(f"  {o} -> pekerjaan {tugas[o]}")
