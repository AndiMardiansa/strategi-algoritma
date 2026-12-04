"""Travelling Salesman Problem (TSP) - Exhaustive Search
=====================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: 4 kota a, b, c, d dengan matriks jarak simetris:
    a-b = 5, a-c = 12, a-d = 10, b-c = 8, b-d = 15, c-d = 9.

Cara brute force (exhaustive search): tetapkan kota awal a, lalu
enumerasi semua permutasi kota sisanya (3! = 6 tur), hitung bobot
tiap tur, dan ambil yang terpendek.

Kompleksitas waktu: O(n!) untuk n kota -- tidak layak untuk n besar.
"""


from itertools import permutations


# Matriks jarak simetris (jarak kota ke dirinya sendiri = 0).
JARAK = {
    ("a", "b"): 5, ("a", "c"): 12, ("a", "d"): 10,
    ("b", "c"): 8, ("b", "d"): 15, ("c", "d"): 9,
}


def jarak(kota1, kota2):
    """Jarak antara dua kota (simetris)."""
    if kota1 == kota2:
        return 0
    pasangan = (kota1, kota2) if kota1 < kota2 else (kota2, kota1)
    return JARAK[pasangan]


def bobot_tur(tur):
    """Bobot total tur tertutup (kembali ke kota awal)."""
    total = 0
    for i in range(len(tur) - 1):
        total += jarak(tur[i], tur[i + 1])
    total += jarak(tur[-1], tur[0])  # kembali ke kota awal
    return total


def tsp(kota, awal="a"):
    """Enumerasi semua tur dari kota awal; kembalikan
    (daftar (tur, bobot), tur_terbaik, bobot_terbaik)."""
    sisanya = [k for k in kota if k != awal]
    semua_tur = []
    tur_terbaik, bobot_terbaik = None, float("inf")
    for perm in permutations(sisanya):
        tur = [awal] + list(perm) + [awal]
        bobot = bobot_tur(tur)
        semua_tur.append((tur, bobot))
        if bobot < bobot_terbaik:
            tur_terbaik, bobot_terbaik = tur, bobot
    return semua_tur, tur_terbaik, bobot_terbaik


if __name__ == "__main__":
    kota = ["a", "b", "c", "d"]
    semua_tur, tur_terbaik, bobot_terbaik = tsp(kota, awal="a")
    print("Semua tur (kota awal a):")
    for tur, bobot in semua_tur:
        print("  " + "-".join(tur), "=", bobot)
    print("\nTur optimal:", "-".join(tur_terbaik),
          "dengan bobot", bobot_terbaik)
