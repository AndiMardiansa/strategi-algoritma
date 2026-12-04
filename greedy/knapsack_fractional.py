"""
Fractional Knapsack — Algoritma Greedy
=======================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: seperti 0/1 Knapsack, tetapi objek BOLEH diambil sebagian
(0 <= x[i] <= 1). Bila kapasitas tersisa tidak cukup untuk mengambil
satu objek utuh, ambil fraksinya sebesar (K - total_bobot) / w[i].

Prosedur FractionalKnapsack dari slide:
    1. Urutkan objek berdasarkan density (p/w) menurun.
    2. Ambil objek utuh selama masih muat.
    3. Bila objek berikutnya tidak muat, ambil fraksinya
       (K - total_bobot) / w[i] dan berhenti.

Kompleksitas waktu:
    O(n log n) untuk pengurutan, ditambah O(n) untuk proses
    pengambilan.

Kapan greedy optimal / tidak optimal:
    - OPTIMAL bila strateginya by density (p/w menurun). Berbeda
      dengan 0/1 Knapsack, di sini greedy by density SELALU
      menghasilkan profit maksimum, karena fraksi terakhir mengisi
      kapasitas secara tepat tanpa ada ruang yang terbuang.
    - TIDAK OPTIMAL untuk strategi by profit maupun by weight
      (lihat Contoh 9 di demo: keduanya kalah dari by density).

Hanya memakai Python standard library.
"""


def knapsack_fractional(objek, kapasitas, strategi="density"):
    """Menyelesaikan Fractional Knapsack dengan strategi greedy.

    Parameter:
        objek     : list[tuple] — (bobot, profit) tiap objek.
        kapasitas : kapasitas knapsack K.
        strategi  : "profit" | "weight" | "density".

    Mengembalikan:
        (X, total_bobot, total_profit) dengan X = vektor fraksi
        (0 <= X[i] <= 1).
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

    x = [0.0] * n
    total_bobot = 0.0
    total_profit = 0.0
    for i in urutan:
        w, p = objek[i]
        if total_bobot + w <= kapasitas:
            # Ambil utuh.
            x[i] = 1.0
            total_bobot += w
            total_profit += p
        else:
            # Ambil fraksi sebanyak kapasitas yang tersisa.
            sisa = kapasitas - total_bobot
            if sisa > 0:
                fraksi = sisa / w
                x[i] = fraksi
                total_bobot += fraksi * w
                total_profit += fraksi * p
            break
    return x, total_bobot, total_profit


def _format_fraksi(nilai):
    """Memformat bilangan: tampilkan sebagai pecahan bila nilainya
    pecahan sederhana (1/2, 2/3, 2/15), kalau tidak tampilkan
    desimalnya."""
    from fractions import Fraction
    pecahan = Fraction(nilai).limit_denominator(100)
    if pecahan.denominator == 1:
        return str(pecahan.numerator)
    return f"{pecahan.numerator}/{pecahan.denominator}"


def _vektor(x):
    return "(" + ", ".join(_format_fraksi(v) for v in x) + ")"


if __name__ == "__main__":
    print("=== Fractional Knapsack — Greedy ===\n")

    # Contoh 9 dari slide.
    objek = [(18, 25), (15, 24), (10, 15)]
    kapasitas = 20
    print("Contoh 9:")
    print(f"  Objek (bobot, profit): {objek}")
    print(f"  Kapasitas K = {kapasitas}")
    print("  Density p/w: objek 1 = 25/18 = 1,39; objek 2 = 24/15 = 1,6; "
          "objek 3 = 15/10 = 1,5\n")

    for strategi in ("density", "weight", "profit"):
        x, bobot, profit = knapsack_fractional(objek, kapasitas, strategi)
        keterangan = ""
        if strategi == "density":
            keterangan = "  <-- OPTIMAL (greedy by density selalu optimal)"
        print(f"  Greedy by {strategi:<7}: X = {_vektor(x)}, "
              f"bobot = {bobot:g}, profit = {profit}{keterangan}")

    print("\n  -> By density: ambil objek 2 utuh (15), lalu fraksi 1/2 "
          "objek 3 (5/10); profit 24 + 7,5 = 31,5.")
    print("  -> By weight: objek 3 utuh (10), lalu fraksi 2/3 objek 2; "
          "profit 15 + 16 = 31,0.")
    print("  -> By profit: objek 1 utuh (18), lalu fraksi 2/15 objek 2; "
          "profit 25 + 3,2 = 28,2.")
