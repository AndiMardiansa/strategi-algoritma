# Bujursangkar Ajaib 3x3 (Brute Force)
# Ide: coba semua permutasi angka 1..9 ke dalam kotak 3x3,
# lalu periksa apakah tiap baris, kolom, dan diagonal
# jumlahnya 15. Kompleksitas: O(9!) dengan pemeriksaan O(1).

from itertools import permutations

solusi = []
for perm in permutations(range(1, 10)):
    baris1 = [perm[0], perm[1], perm[2]]
    baris2 = [perm[3], perm[4], perm[5]]
    baris3 = [perm[6], perm[7], perm[8]]

    if baris1[0] + baris1[1] + baris1[2] != 15:
        continue
    if baris2[0] + baris2[1] + baris2[2] != 15:
        continue
    if baris3[0] + baris3[1] + baris3[2] != 15:
        continue
    if baris1[0] + baris2[0] + baris3[0] != 15:
        continue
    if baris1[1] + baris2[1] + baris3[1] != 15:
        continue
    if baris1[2] + baris2[2] + baris3[2] != 15:
        continue
    if baris1[0] + baris2[1] + baris3[2] != 15:
        continue
    if baris1[2] + baris2[1] + baris3[0] != 15:
        continue

    solusi.append([baris1, baris2, baris3])

print("Ditemukan " + str(len(solusi)) + " solusi bujursangkar ajaib 3x3:")
for i in range(len(solusi)):
    print("Solusi " + str(i + 1) + ":")
    for baris in solusi[i]:
        teks = ""
        for x in baris:
            teks = teks + str(x) + " "
        print("  " + teks[:-1])
