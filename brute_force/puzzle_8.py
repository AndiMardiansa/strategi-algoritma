"""Fungsi Heuristik 8-Puzzle (Brute Force / Heuristic Search)
==========================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

8-puzzle: kotak 3x3 berisi ubin bernomor 1..8 dan satu sel kosong (0).
Tujuan: mencapai status akhir
    [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 0]]

Fungsi heuristik h(n) (slide): jumlah ubin yang TIDAK berada pada
posisi status akhir. Sel kosong (blank) tidak dihitung.

h(n) dipakai untuk memperkirakan "jarak" status saat ini ke status
akhir: makin kecil h(n), makin dekat ke solusi. Pada status akhir,
h = 0.

Kompleksitas waktu: O(1) untuk papan 3x3 (selalu 9 sel diperiksa).
"""


STATUS_AKHIR = [[1, 2, 3],
                [4, 5, 6],
                [7, 8, 0]]


def h(status, target=STATUS_AKHIR):
    """Jumlah ubin yang tidak berada pada posisi target (blank tidak
    dihitung)."""
    salah_tempat = 0
    for baris in range(3):
        for kolom in range(3):
            nilai = status[baris][kolom]
            if nilai != 0 and nilai != target[baris][kolom]:
                salah_tempat += 1
    return salah_tempat


if __name__ == "__main__":
    status_awal = [[3, 2, 8],
                   [1, 5, 4],
                   [7, 6, 0]]
    print("Status awal:")
    for baris in status_awal:
        print(" ", baris)
    print("h(status awal) =", h(status_awal))

    print("\nStatus akhir:")
    for baris in STATUS_AKHIR:
        print(" ", baris)
    print("h(status akhir) =", h(STATUS_AKHIR))
