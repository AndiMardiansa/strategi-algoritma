"""
Penjadwalan Multiprosesor LPT — Algoritma Greedy
=================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy (Soal Latihan 1)

Masalah: ada m prosesor identik dan n job, job ke-i membutuhkan
waktu t[i]. Tiap job dikerjakan satu prosesor sampai selesai (tanpa
preemption). Makespan = waktu selesai prosesor yang paling lama
(total waktu prosesor terlama). Cari penjadwalan yang meminimumkan
makespan.

Strategi LPT (Longest Processing Time first):
    1. Urutkan job dari waktu TERBESAR ke terkecil.
    2. Tiap job dimasukkan ke prosesor yang saat itu total waktunya
       PALING KECIL (bila seri, pilih prosesor bernomor terkecil).

Kompleksitas waktu:
    O(n log n) untuk pengurutan, ditambah O(n * m) untuk memilih
    prosesor paling ringan tiap job (dapat dipercepat dengan heap
    menjadi O(n log m)).

Kapan greedy optimal / tidak optimal:
    - TIDAK SELALU OPTIMAL. LPT adalah heuristik: ia memberi
      makespan paling banyak 4/3 kali optimal (untuk m >= 2),
      tetapi dapat kalah dari optimal — lihat demo di bawah:
      LPT menghasilkan makespan 35, sedangkan optimal 34.
    - Solusi optimal memerlukan pencarian eksak (misalnya
      brute force, yang hanya layak untuk n kecil) — lihat fungsi
      makespan_optimal_bruteforce sebagai pembanding.

Hanya memakai Python standard library.
"""

from itertools import product


def lpt(jobs, jumlah_prosesor):
    """Menjadwalkan job ke prosesor dengan strategi LPT.

    Parameter:
        jobs            : list[int] — waktu tiap job.
        jumlah_prosesor : int — banyak prosesor (m).

    Mengembalikan:
        (pembagian, makespan) dengan pembagian[i] = list job pada
        prosesor ke-i (indeks 0 = prosesor 1), dan makespan =
        total waktu prosesor terlama.
    """
    if jumlah_prosesor <= 0:
        raise ValueError("Jumlah prosesor harus >= 1.")
    # Urutkan job dari waktu terbesar ke terkecil.
    terurut = sorted(jobs, reverse=True)
    pembagian = [[] for _ in range(jumlah_prosesor)]
    beban = [0] * jumlah_prosesor
    for job in terurut:
        # Prosesor dengan total waktu paling kecil (seri -> nomor
        # terkecil, karena min mengembalikan indeks pertama).
        k = min(range(jumlah_prosesor), key=lambda i: beban[i])
        pembagian[k].append(job)
        beban[k] += job
    return pembagian, max(beban)


def makespan_optimal_bruteforce(jobs, jumlah_prosesor):
    """Makespan optimal dengan brute force (mencoba semua m^n
    penempatan job). Hanya layak untuk n kecil; dipakai sebagai
    pembanding. Mengembalikan (pembagian, makespan)."""
    terbaik = None
    pembagian_terbaik = None
    for penempatan in product(range(jumlah_prosesor), repeat=len(jobs)):
        beban = [0] * jumlah_prosesor
        pembagian = [[] for _ in range(jumlah_prosesor)]
        for job, p in zip(jobs, penempatan):
            pembagian[p].append(job)
            beban[p] += job
        makespan = max(beban)
        if terbaik is None or makespan < terbaik:
            terbaik = makespan
            pembagian_terbaik = pembagian
    return pembagian_terbaik, terbaik


if __name__ == "__main__":
    print("=== Penjadwalan Multiprosesor LPT — Greedy ===\n")

    # Soal Latihan 1: 9 job, 3 prosesor.
    jobs = [3, 5, 6, 10, 11, 14, 15, 18, 20]
    m = 3
    print(f"Job (waktu): {jobs}")
    print(f"Jumlah prosesor: {m}")
    print(f"Job terurut menurun (LPT): {sorted(jobs, reverse=True)}\n")

    pembagian, makespan = lpt(jobs, m)
    print("Hasil LPT:")
    for i, daftar in enumerate(pembagian, start=1):
        print(f"  P{i} = {daftar} (total {sum(daftar)})")
    print(f"  Makespan LPT = {makespan}")

    pembagian_opt, makespan_opt = makespan_optimal_bruteforce(jobs, m)
    print("\nSolusi optimal (brute force):")
    for i, daftar in enumerate(pembagian_opt, start=1):
        print(f"  P{i} = {sorted(daftar, reverse=True)} "
              f"(total {sum(daftar)})")
    print(f"  Makespan optimal = {makespan_opt}")
    print("\n  -> LPT menghasilkan makespan 35, sedangkan optimal 34")
    print("     (misalnya P1=[20,14], P2=[18,11,5], P3=[15,10,6,3]).")
    print("     Jadi LPT TIDAK selalu optimal.")
