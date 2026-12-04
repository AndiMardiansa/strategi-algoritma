"""
Penukaran Uang (Coin Exchange) — Algoritma Greedy
==================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Strategi greedy:
    Pada tiap langkah pilih koin bernilai terbesar yang tidak melebihi
    sisa jumlah yang harus ditukar, lalu kurangi sisa dengan nilai koin
    tersebut. Ulangi sampai sisa menjadi nol. Koin diurutkan menurun
    terlebih dahulu.

Kompleksitas waktu:
    O(n log n) untuk mengurutkan n jenis koin, ditambah O(k) untuk
    proses penukaran, dengan k = banyak koin yang dipakai.

Kapan greedy optimal / tidak optimal:
    - OPTIMAL untuk sistem koin "kanonik", misalnya koin Amerika
      (1, 5, 10, 25) dan pecahan Rupiah (100, 200, 500, 1000, ...):
      greedy selalu menghasilkan jumlah koin minimum.
    - TIDAK OPTIMAL untuk sistem koin sembarang. Contoh tandingan
      dari slide: A = 7 dengan koin [5, 4, 3, 1] -> greedy memakai
      [5, 1, 1] (3 koin), padahal optimal [4, 3] (2 koin).
    Untuk sistem koin sembarang, solusi optimal dicari dengan
    Dynamic Programming (fungsi tukar_uang_optimal di bawah).

Hanya memakai Python standard library.
"""


def tukar_uang(jumlah, koin):
    """Menukar `jumlah` dengan strategi greedy.

    Parameter:
        jumlah : int — jumlah uang yang harus ditukar (>= 0).
        koin   : list[int] — nilai-nilai koin yang tersedia
                 (diasumsikan tersedia dalam jumlah tak terbatas).

    Mengembalikan:
        list[int] — koin-koin yang dipakai, terurut menurun.

    Melempar ValueError bila jumlah tidak dapat ditukar persis
    (misalnya bila tidak ada koin 1).
    """
    if jumlah < 0:
        raise ValueError("Jumlah tidak boleh negatif.")
    koin_terurut = sorted(koin, reverse=True)
    sisa = jumlah
    hasil = []
    for k in koin_terurut:
        while sisa >= k:
            hasil.append(k)
            sisa -= k
    if sisa != 0:
        raise ValueError(
            f"Jumlah {jumlah} tidak dapat ditukar persis dengan koin {koin}."
        )
    return hasil


def tukar_uang_optimal(jumlah, koin):
    """Solusi optimal (jumlah koin minimum) dengan Dynamic Programming.

    Dipakai sebagai pembanding untuk menunjukkan kapan greedy gagal.
    Kompleksitas waktu O(A * n), dengan A = jumlah dan n = banyak
    jenis koin. Mengembalikan None bila jumlah tidak dapat ditukar.
    """
    if jumlah < 0:
        raise ValueError("Jumlah tidak boleh negatif.")
    tak_hingga = float("inf")
    # dp[a] = jumlah koin minimum untuk menukar a;
    # pilihan[a] = koin terakhir yang dipakai pada solusi optimal untuk a.
    dp = [tak_hingga] * (jumlah + 1)
    pilihan = [-1] * (jumlah + 1)
    dp[0] = 0
    for a in range(1, jumlah + 1):
        for k in koin:
            if k <= a and dp[a - k] + 1 < dp[a]:
                dp[a] = dp[a - k] + 1
                pilihan[a] = k
    if dp[jumlah] == tak_hingga:
        return None
    hasil = []
    a = jumlah
    while a > 0:
        k = pilihan[a]
        hasil.append(k)
        a -= k
    return sorted(hasil, reverse=True)


def _tampil(judul, jumlah, koin):
    """Menampilkan perbandingan greedy vs optimal untuk satu kasus."""
    greedy = tukar_uang(jumlah, koin)
    optimal = tukar_uang_optimal(jumlah, koin)
    print(judul)
    print(f"  Jumlah         : {jumlah}, koin tersedia : {koin}")
    print(f"  Greedy         : {greedy} ({len(greedy)} koin)")
    print(f"  Optimal (DP)   : {optimal} ({len(optimal)} koin)")
    if len(greedy) == len(optimal):
        print("  -> Greedy OPTIMAL.")
    else:
        print("  -> Greedy TIDAK OPTIMAL (memakai lebih banyak koin).")
    print()


if __name__ == "__main__":
    print("=== Penukaran Uang (Coin Exchange) — Greedy ===\n")

    # Contoh dari slide: A = 32, koin Amerika [1, 5, 10, 25]
    _tampil("Contoh slide:", 32, [1, 5, 10, 25])

    # Contoh tandingan dari slide: greedy TIDAK optimal.
    print("Contoh tandingan (greedy tidak optimal):")
    _tampil("  a)", 7, [5, 4, 3, 1])
    _tampil("  b)", 15, [10, 7, 1])
    _tampil("  c)", 20, [15, 10, 1])

    # Contoh Rupiah.
    print("Contoh Rupiah: Rp178.400")
    pecahan = [100000, 50000, 20000, 5000, 2000, 1000, 500, 200, 100]
    hasil_rupiah = tukar_uang(178400, pecahan)
    print(f"  Pecahan tersedia : {pecahan}")
    print(f"  Greedy           : {hasil_rupiah} "
          f"({len(hasil_rupiah)} lembar/koin)")
    print(f"  Total            : Rp{sum(hasil_rupiah):,}")
    print("  -> Untuk pecahan Rupiah, greedy optimal (sistem kanonik).")
