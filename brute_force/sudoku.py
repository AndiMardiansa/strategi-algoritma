"""Solver Sudoku dengan Backtracking (Brute Force)
================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Langkah sesuai slide:
    1. Cari sel kosong pertama (bernilai 0).
    2. Coba isi dengan angka 1..9 satu per satu.
    3. Periksa apakah angka itu melanggar aturan: tidak boleh ada
       angka sama di baris, kolom, atau kotak 3x3 yang sama.
    4. Jika aman, lanjut ke sel kosong berikutnya (rekursi).
    5. Jika buntu (tidak ada angka yang bisa diisi), backtrack:
       mundur ke sel sebelumnya dan naikkan angkanya.

Kompleksitas waktu: O(9^(jumlah sel kosong)) pada kasus terburuk,
tetapi pemeriksaan aturan memangkas sebagian besar cabang.
"""


def aman(papan, baris, kolom, angka):
    """True jika angka boleh diletakkan di (baris, kolom)."""
    # Periksa baris
    if angka in papan[baris]:
        return False
    # Periksa kolom
    for b in range(9):
        if papan[b][kolom] == angka:
            return False
    # Periksa kotak 3x3
    baris_awal, kolom_awal = 3 * (baris // 3), 3 * (kolom // 3)
    for b in range(baris_awal, baris_awal + 3):
        for k in range(kolom_awal, kolom_awal + 3):
            if papan[b][k] == angka:
                return False
    return True


def selesaikan(papan):
    """Isi papan Sudoku secara in-place; True jika ada solusi."""
    for baris in range(9):
        for kolom in range(9):
            if papan[baris][kolom] == 0:  # sel kosong pertama
                for angka in range(1, 10):
                    if aman(papan, baris, kolom, angka):
                        papan[baris][kolom] = angka
                        if selesaikan(papan):
                            return True
                        papan[baris][kolom] = 0  # backtrack
                return False  # buntu: tidak ada angka yang cocok
    return True  # tidak ada sel kosong -> selesai


def valid(papan):
    """Periksa apakah papan 9x9 terisi penuh dan valid (1..9 di tiap
    baris, kolom, dan kotak 3x3)."""
    angka = set(range(1, 10))
    for b in range(9):
        if set(papan[b]) != angka:
            return False
        if {papan[k][b] for k in range(9)} != angka:
            return False
    for br in range(0, 9, 3):
        for kl in range(0, 9, 3):
            kotak = {papan[b][k] for b in range(br, br + 3)
                     for k in range(kl, kl + 3)}
            if kotak != angka:
                return False
    return True


def cetak(papan):
    for baris in papan:
        print(" ".join(str(x) for x in baris))


if __name__ == "__main__":
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]
    solusi_benar = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    print("Puzzle:")
    cetak(puzzle)
    berhasil = selesaikan(puzzle)
    print("\nSolusi ditemukan:", berhasil)
    cetak(puzzle)
    print("\nSolusi valid (tiap baris/kolom/kotak berisi 1..9):",
          valid(puzzle))
    print("Solusi sama dengan solusi yang diharapkan:",
          puzzle == solusi_benar)
