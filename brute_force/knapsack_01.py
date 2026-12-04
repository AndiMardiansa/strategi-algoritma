"""0/1 Knapsack - Exhaustive Search
==================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: n objek, tiap objek i punya bobot w[i] dan keuntungan p[i].
Pilih himpunan bagian objek dengan total bobot <= kapasitas K
sehingga total keuntungan maksimum. Tiap objek diambil (1) atau
tidak (0) -- tidak boleh diambil sebagian.

Cara brute force: enumerasi semua 2^n himpunan bagian (semua vektor
X biner), hitung total bobot dan keuntungan tiap himpunan, buang yang
tidak layak (bobot > K), ambil yang keuntungannya terbesar.

Kompleksitas waktu: O(n * 2^n) -- ada 2^n himpunan, tiap himpunan
butuh O(n) untuk menjumlahkan bobot dan keuntungan.
"""


from itertools import product


def knapsack_01(objek, kapasitas):
    """Kembalikan (keuntungan_maks, vektor_X, indeks_terpilih).

    objek: list (bobot, profit).
    """
    n = len(objek)
    keuntungan_terbaik = 0
    x_terbaik = [0] * n
    for kombinasi in product([0, 1], repeat=n):
        bobot = sum(objek[i][0] * kombinasi[i] for i in range(n))
        if bobot > kapasitas:
            continue  # tidak layak
        keuntungan = sum(objek[i][1] * kombinasi[i] for i in range(n))
        if keuntungan > keuntungan_terbaik:
            keuntungan_terbaik = keuntungan
            x_terbaik = list(kombinasi)
    indeks = [i for i, x in enumerate(x_terbaik) if x == 1]
    return keuntungan_terbaik, x_terbaik, indeks


if __name__ == "__main__":
    # (bobot, profit); objek diberi nomor 1..4
    objek = [(2, 20), (5, 30), (10, 50), (5, 10)]
    K = 16
    keuntungan, x, indeks = knapsack_01(objek, K)
    print("Objek (bobot, profit):", objek)
    print("Kapasitas K =", K)
    print("Keuntungan maksimum:", keuntungan)
    print("Objek terpilih (indeks 0-based):", indeks,
          "-> objek", [i + 1 for i in indeks])
    print("Vektor X =", tuple(x))
