# Travelling Salesman Problem (Brute Force)
# Ide: coba semua urutan kunjungan kota (permutasi), hitung bobot
# tiap tur, lalu ambil tur dengan bobot terkecil.
# Kompleksitas: O((n-1)!) untuk n kota -- tidak praktis untuk n besar.

from itertools import permutations

# Matriks jarak simetris (jarak kota ke dirinya sendiri = 0)
JARAK = {
    ("a", "b"): 5,
    ("a", "c"): 12,
    ("a", "d"): 10,
    ("b", "c"): 8,
    ("b", "d"): 15,
    ("c", "d"): 9,
}
kota = ["a", "b", "c", "d"]
awal = "a"
sisanya = ["b", "c", "d"]

semua_tur = []
tur_terbaik = None
bobot_terbaik = 999999

for perm in permutations(sisanya):
    tur = ["a"]
    for k in perm:
        tur.append(k)
    tur.append("a")

    # Hitung bobot tur: jumlah jarak tiap sisi yang dilalui,
    # termasuk sisi kembali dari kota terakhir ke kota awal
    total = 0
    for i in range(len(tur) - 1):
        k1 = tur[i]
        k2 = tur[i + 1]
        if k1 == k2:
            jarak = 0
        else:
            if k1 < k2:
                pasangan = (k1, k2)
            else:
                pasangan = (k2, k1)
            jarak = JARAK[pasangan]
        total = total + jarak

    semua_tur.append((tur, total))
    if total < bobot_terbaik:
        tur_terbaik = tur
        bobot_terbaik = total

print("Semua tur (kota awal a):")
for tur, bobot in semua_tur:
    print("  " + "-".join(tur), "=", bobot)

print()
print("Tur optimal:", "-".join(tur_terbaik), "dengan bobot", bobot_terbaik)
