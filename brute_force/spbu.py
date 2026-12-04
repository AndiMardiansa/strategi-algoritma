# Stasiun Pengisian Bahan Bakar (Brute Force)
# Ide: coba semua himpunan SPBU dari yang terkecil (0 pemberhentian)
# sampai yang terbesar. Himpunan pertama yang memungkinkan mobil
# sampai ke tujuan dengan tangki 30 km adalah yang minimum.
# Kompleksitas: O(2^n * n).

from itertools import combinations

spbu_km = [10, 25, 30, 40, 50, 75, 80]
tujuan = 100
jangkauan = 30

hasil = None
for r in range(len(spbu_km) + 1):
    if hasil is not None:
        break
    for kombinasi in combinations(spbu_km, r):
        titik = [0]
        for km in kombinasi:
            titik.append(km)
        titik.append(tujuan)
        layak = True
        for i in range(len(titik) - 1):
            if titik[i + 1] - titik[i] > jangkauan:
                layak = False
        if layak:
            hasil = list(kombinasi)
            break

print("SPBU di km:", spbu_km)
print("Jangkauan tangki: 30 km, tujuan: km 100")
print("Pemberhentian minimum: " + str(len(hasil)) + " kali, di km " + str(hasil))

rute = [0]
for km in hasil:
    rute.append(km)
rute.append(100)

teks_rute = ""
for km in rute:
    teks_rute = teks_rute + str(km) + " -> "
teks_rute = teks_rute[:-4]

segmen = []
for i in range(len(rute) - 1):
    segmen.append(rute[i + 1] - rute[i])

print("Rute:", teks_rute, "-> jarak tiap segmen:", segmen)
