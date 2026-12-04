"""SPBU (Soal UTS 2011) - Brute Force
====================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: perjalanan dari km 0 ke km 100. SPBU terletak di km
10, 25, 30, 40, 50, 75, 80. Tangki cukup untuk menempuh 30 km.
Cari pemberhentian sesedikit mungkin agar sampai di km 100.

Cara brute force: enumerasi semua himpunan bagian dari SPBU
(2^7 = 128 kemungkinan). Sebuah himpunan layak bila jarak antar
pemberhentian berurutan -- termasuk titik awal 0 dan tujuan 100 --
tidak ada yang melebihi 30 km. Dari semua himpunan yang layak,
pilih yang jumlah pemberhentiannya paling sedikit.

Kompleksitas waktu: O(2^n * n) -- ada 2^n himpunan bagian, tiap
himpunan butuh O(n) untuk memeriksa jarak antar pemberhentian.
"""


from itertools import combinations


def spbu(spbu_km, tujuan=100, jangkauan=30):
    """Kembalikan daftar km pemberhentian tersedikit yang layak,
    atau None bila tidak ada rute yang layak."""
    n = len(spbu_km)
    for r in range(n + 1):  # coba dari 0 pemberhentian, lalu 1, 2, ...
        for kombinasi in combinations(spbu_km, r):
            titik = [0] + list(kombinasi) + [tujuan]
            layak = all(titik[i + 1] - titik[i] <= jangkauan
                        for i in range(len(titik) - 1))
            if layak:
                return list(kombinasi)
    return None


if __name__ == "__main__":
    spbu_km = [10, 25, 30, 40, 50, 75, 80]
    hasil = spbu(spbu_km)
    print("SPBU di km:", spbu_km)
    print("Jangkauan tangki: 30 km, tujuan: km 100")
    print(f"Pemberhentian minimum: {len(hasil)} kali, di km {hasil}")
    rute = [0] + hasil + [100]
    print("Rute:", " -> ".join(str(km) for km in rute),
          "-> jarak tiap segmen:",
          [rute[i + 1] - rute[i] for i in range(len(rute) - 1)])
