# 0/1 Knapsack (Brute Force)
# Ide: coba semua kombinasi objek (ambil/tidak), hitung bobot
# dan profitnya, ambil kombinasi dengan profit terbesar yang
# bobotnya tidak melebihi kapasitas K.
# Kompleksitas: O(2^n).

from itertools import product

# Objek sebagai (bobot, profit)
objek = [(2, 20), (5, 30), (10, 50), (5, 10)]
K = 16
n = len(objek)

keuntungan_terbaik = 0
x_terbaik = [0, 0, 0, 0]

for kombinasi in product([0, 1], repeat=n):
    bobot = 0
    for i in range(n):
        bobot = bobot + objek[i][0] * kombinasi[i]
    if bobot > K:
        continue
    keuntungan = 0
    for i in range(n):
        keuntungan = keuntungan + objek[i][1] * kombinasi[i]
    if keuntungan > keuntungan_terbaik:
        keuntungan_terbaik = keuntungan
        x_terbaik = list(kombinasi)

indeks = []
for i in range(n):
    if x_terbaik[i] == 1:
        indeks.append(i)

nomor_objek = []
for i in indeks:
    nomor_objek.append(i + 1)

print("Objek (bobot, profit):", objek)
print("Kapasitas K =", K)
print("Keuntungan maksimum:", keuntungan_terbaik)
print("Objek terpilih (indeks 0-based):", indeks, "-> objek", nomor_objek)
print("Vektor X =", tuple(x_terbaik))
