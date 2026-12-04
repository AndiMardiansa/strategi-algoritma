# Pasangan Titik Terdekat / Closest Pair (Brute Force)
# Ide: untuk semua pasangan titik, hitung jarak Euclidean
# d = akar((x1-x2)^2 + (y1-y2)^2), lalu ambil yang terkecil.
# Kompleksitas waktu O(n^2) -- ada n(n-1)/2 pasangan titik.

import math

titik = [(0, 0), (1, 1), (3, 4), (5, 1)]
n = len(titik)

pasangan_terbaik = None
jarak_terkecil = 999999
for i in range(n):
    for j in range(i + 1, n):
        dx = titik[i][0] - titik[j][0]
        dy = titik[i][1] - titik[j][1]
        jarak = math.sqrt(dx * dx + dy * dy)
        if jarak < jarak_terkecil:
            jarak_terkecil = jarak
            pasangan_terbaik = (titik[i], titik[j])

p = pasangan_terbaik[0]
q = pasangan_terbaik[1]
print("Titik:", titik)
print(f"Pasangan terdekat: {p} - {q}, jarak = {jarak_terkecil:.3f} "
      f"(akar 2 = {math.sqrt(2):.3f})")
