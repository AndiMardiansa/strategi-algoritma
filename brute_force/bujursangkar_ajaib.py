"""Bujursangkar Ajaib 3x3 (Magic Square) - Exhaustive Search
==========================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: susun angka 1..9 pada kotak 3x3 sehingga setiap baris, kolom,
dan kedua diagonal berjumlah 15 (konstanta ajaib untuk n=3 adalah
n(n^2+1)/2 = 15).

Cara brute force: enumerasi semua permutasi 1..9 (9! = 362.880),
uji tiap susunan. Heuristik slide: periksa dulu apakah 3 angka
pertama (baris pertama) berjumlah 15; jika tidak, langsung tolak
tanpa memeriksa baris/kolom/diagonal lainnya.

Kompleksitas waktu: O(9!) pada kasus terburuk; heuristik memangkas
sebagian besar permutasi sejak baris pertama.
"""


from itertools import permutations


def adalah_ajaib(susunan):
    """True jika susunan 9 angka (baris demi baris) membentuk
    bujursangkar ajaib 3x3 dengan jumlah 15."""
    # Heuristik slide: baris pertama harus berjumlah 15, kalau tidak
    # langsung tolak tanpa memeriksa sisanya.
    if sum(susunan[0:3]) != 15:
        return False
    baris = [susunan[0:3], susunan[3:6], susunan[6:9]]
    for b in baris:
        if sum(b) != 15:
            return False
    for k in range(3):
        if baris[0][k] + baris[1][k] + baris[2][k] != 15:
            return False
    if baris[0][0] + baris[1][1] + baris[2][2] != 15:
        return False
    if baris[0][2] + baris[1][1] + baris[2][0] != 15:
        return False
    return True


def cari_semua_solusi():
    """Kembalikan list semua bujursangkar ajaib 3x3 (ada 8)."""
    solusi = []
    for perm in permutations(range(1, 10)):
        if adalah_ajaib(perm):
            solusi.append([list(perm[0:3]), list(perm[3:6]),
                           list(perm[6:9])])
    return solusi


def cetak(kotak):
    for baris in kotak:
        print("  " + " ".join(str(x) for x in baris))


if __name__ == "__main__":
    solusi = cari_semua_solusi()
    print(f"Ditemukan {len(solusi)} solusi bujursangkar ajaib 3x3:")
    for i, kotak in enumerate(solusi, 1):
        print(f"Solusi {i}:")
        cetak(kotak)
