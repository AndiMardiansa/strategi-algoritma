# Assignment Problem / Masalah Penugasan (Brute Force)
# Ide: coba semua cara menugaskan n pekerjaan ke n orang
# (n! permutasi), hitung total biaya, ambil yang termurah.
# Kompleksitas: O(n!) -- tidak praktis untuk n besar.

from itertools import permutations

C = [
    [9, 2, 7, 8],
    [6, 4, 3, 7],
    [5, 8, 1, 8],
    [7, 6, 9, 4],
]
orang = ["a", "b", "c", "d"]
pekerjaan = [1, 2, 3, 4]
n = 4

biaya_terbaik = 999999
tugas_terbaik = {}

for perm in permutations(range(n)):
    total = 0
    for i in range(n):
        total = total + C[i][perm[i]]
    if total < biaya_terbaik:
        biaya_terbaik = total
        tugas_terbaik = {}
        for i in range(n):
            tugas_terbaik[orang[i]] = pekerjaan[perm[i]]

print("Biaya minimum:", biaya_terbaik)
for o in orang:
    print("  " + o + " -> pekerjaan " + str(tugas_terbaik[o]))
