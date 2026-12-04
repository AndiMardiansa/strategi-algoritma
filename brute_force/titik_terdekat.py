"""Pasangan Titik Terdekat (Closest Pair, Brute Force)
=====================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Algoritma:
    Untuk semua pasangan titik (p, q), hitung jarak Euclidean
    d(p, q) = akar((x1-x2)^2 + (y1-y2)^2), lalu ambil pasangan
    dengan jarak terkecil.

Kompleksitas waktu: O(n^2) -- ada n(n-1)/2 pasangan titik.
(Cara yang lebih cepat memakai divide and conquer, O(n log n).)
"""


import math


def titik_terdekat(titik):
    """Kembalikan (titik1, titik2, jarak) pasangan terdekat."""
    n = len(titik)
    pasangan_terbaik = None
    jarak_terkecil = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            dx = titik[i][0] - titik[j][0]
            dy = titik[i][1] - titik[j][1]
            jarak = math.sqrt(dx * dx + dy * dy)
            if jarak < jarak_terkecil:
                jarak_terkecil = jarak
                pasangan_terbaik = (titik[i], titik[j])
    return pasangan_terbaik[0], pasangan_terbaik[1], jarak_terkecil


if __name__ == "__main__":
    titik = [(0, 0), (1, 1), (3, 4), (5, 1)]
    p, q, d = titik_terdekat(titik)
    print("Titik:", titik)
    print(f"Pasangan terdekat: {p} - {q}, jarak = {d:.3f} "
          f"(akar 2 = {math.sqrt(2):.3f})")
