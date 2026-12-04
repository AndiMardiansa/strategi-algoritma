"""
Integer (0/1) Knapsack — Algoritma Greedy
==========================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: diberikan n objek, objek ke-i berbobot w[i] dan berprofit
p[i], serta kapasitas knapsack K. Pilih sebagian objek (tiap objek
diambil utuh atau tidak sama sekali, x[i] = 0 atau 1) sehingga total
bobot <= K dan total profit maksimum.

Tiga strategi greedy dari slide:
    (a) Greedy by profit  : urutkan profit menurun, ambil bila muat.
    (b) Greedy by weight  : urutkan bobot menaik, ambil bila muat.
    (c) Greedy by density : urutkan p/w menurun, ambil bila muat.

Kompleksitas waktu:
    O(n log n) untuk pengurutan, ditambah O(n) untuk proses
    pengambilan.

Kapan greedy optimal / tidak optimal:
    - TIDAK OPTIMAL secara umum untuk 0/1 Knapsack. Ketiga strategi
      di atas dapat gagal, bahkan ketiganya sekaligus (lihat Contoh 8
      di demo). Karena objek tidak boleh diambil sebagian, pilihan
      greedy yang "tampak bagus" dapat menghalangi kombinasi objek
      lain yang total profitnya lebih besar.
    - Solusi optimal untuk 0/1 Knapsack memerlukan Dynamic
      Programming (O(n*K)) atau brute force (O(2^n)) — lihat fungsi
      knapsack_optimal_bruteforce sebagai pembanding.
    - Bandingkan dengan Fractional Knapsack (file
      knapsack_fractional.py): di sana greedy by density SELALU
      optimal karena objek boleh diambil sebagian.

Hanya memakai Python standard library.
"""


def knapsack_greedy(objek, kapasitas, strategi="density"):
    """Menyelesaikan 0/1 Knapsack dengan salah satu strategi greedy.

    Parameter:
        objek     : list[tuple] — (bobot, profit) tiap objek.
        kapasitas : int — kapasitas knapsack K.
        strategi  : "profit" | "weight" | "density".

    Mengembalikan:
        (X, total_bobot, total_profit) dengan X = vektor 0/1
        (X[i] = 1 bila objek ke-i diambil).
    """
    n = len(objek)
    if strategi == "profit":
        # Profit terbesar dulu.
        urutan = sorted(range(n), key=lambda i: objek[i][1], reverse=True)
    elif strategi == "weight":
        # Bobot terkecil dulu.
        urutan = sorted(range(n), key=lambda i: objek[i][0])
    elif strategi == "density":
        # Rasio profit/bobot terbesar dulu.
        urutan = sorted(range(n),
                        key=lambda i: objek[i][1] / objek[i][0],
                        reverse=True)
    else:
        raise ValueError(f"Strategi tidak dikenal: {strategi}")

    x = [0] * n
    total_bobot = 0
    total_profit = 0
    for i in urutan:
        w, p = objek[i]
        # Ambil utuh bila masih muat; bila tidak muat, lewati
        # (tetap lanjut ke objek berikutnya).
        if total_bobot + w <= kapasitas:
            x[i] = 1
            total_bobot += w
            total_profit += p
    return x, total_bobot, total_profit


def knapsack_optimal_bruteforce(objek, kapasitas):
    """Solusi optimal 0/1 Knapsack dengan brute force (enumerasi
    semua 2^n himpunan). Hanya layak untuk n kecil; dipakai sebagai
    pembanding. Mengembalikan (X, total_bobot, total_profit)."""
    n = len(objek)
    x_terbaik = [0] * n
    bobot_terbaik = 0
    profit_terbaik = 0
    for mask in range(1 << n):
        bobot = 0
        profit = 0
        x = [0] * n
        for i in range(n):
            if mask & (1 << i):
                bobot += objek[i][0]
                profit += objek[i][1]
                x[i] = 1
        if bobot <= kapasitas and profit > profit_terbaik:
            x_terbaik, bobot_terbaik, profit_terbaik = x, bobot, profit
    return x_terbaik, bobot_terbaik, profit_terbaik


def _vektor(x):
    """Memformat vektor X sebagai (0, 1, 1, 0)."""
    return "(" + ", ".join(str(v) for v in x) + ")"


def _tampil_contoh(judul, objek, kapasitas):
    print(judul)
    print(f"  Objek (bobot, profit): {objek}")
    print(f"  Kapasitas K = {kapasitas}")
    for strategi in ("profit", "weight", "density"):
        x, bobot, profit = knapsack_greedy(objek, kapasitas, strategi)
        print(f"  Greedy by {strategi:<7}: X = {_vektor(x)}, "
              f"bobot = {bobot}, profit = {profit}")
    x, bobot, profit = knapsack_optimal_bruteforce(objek, kapasitas)
    print(f"  Optimal (brute force): X = {_vektor(x)}, "
          f"bobot = {bobot}, profit = {profit}")
    print()


if __name__ == "__main__":
    print("=== Integer (0/1) Knapsack — Greedy ===\n")

    # Contoh 7 dari slide.
    _tampil_contoh(
        "Contoh 7:",
        [(6, 12), (5, 15), (10, 50), (5, 10)],
        16,
    )
    print("  -> Contoh 7: by profit dan by density mencapai optimal "
          "(profit 65), by weight gagal (profit 37).\n")

    # Contoh 8 dari slide.
    _tampil_contoh(
        "Contoh 8:",
        [(100, 40), (50, 35), (45, 18), (20, 4), (10, 10), (5, 2)],
        100,
    )
    print("  -> Contoh 8: KETIGA strategi gagal (profit terbaik greedy "
          "hanya 51, sedangkan optimal 55).")
    print("  Catatan: vektor optimal hasil brute force adalah "
          "(0, 1, 1, 0, 0, 1) — objek 2, 3, dan 6 — dengan bobot "
          "50+45+5 = 100 dan profit 35+18+2 = 55. Vektor (0, 1, 1, 0, "
          "0, 0) yang tertulis di slide hanya memberi bobot 95 dan "
          "profit 53, jadi angka 1 terakhir tampaknya terlewat di slide.")
