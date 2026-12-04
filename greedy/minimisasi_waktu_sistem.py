"""
Minimisasi Waktu di dalam Sistem — Algoritma Greedy
====================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah (penjadwalan pelanggan / optimal storage on tapes):
    Ada n pelanggan, pelanggan ke-i membutuhkan waktu pelayanan t[i].
    Hanya ada satu pelayan, jadi pelanggan dilayani satu per satu.
    Waktu di dalam sistem untuk seorang pelanggan = waktu tunggu +
    waktu pelayanannya sendiri. Total waktu di dalam sistem T adalah
    jumlah waktu di dalam sistem semua pelanggan.

    Bila urutan pelayanannya p1, p2, ..., pn, maka
        T = t[p1] + (t[p1] + t[p2]) + ... + (t[p1] + ... + t[pn]).

Strategi greedy (optimal):
    Layani pelanggan dengan waktu pelayanan TERKECIL dulu
    (urutkan t menaik). Intuisi: pelanggan yang cepat selesai
    tidak boleh "menahan" banyak pelanggan lain di belakangnya;
    pelanggan yang lama pelayanannya ditaruh paling akhir karena
    ia hanya menahan dirinya sendiri.

Kompleksitas waktu:
    O(n log n), didominasi pengurutan waktu pelayanan.

Kapan greedy optimal / tidak optimal:
    - OPTIMAL untuk masalah ini: pengurutan menaik selalu
      meminimumkan T (dapat dibuktikan dengan argumen pertukaran:
      menukar dua pelanggan yang berurutan dan berurutan-turun
      selalu memperkecil T).

Hanya memakai Python standard library.
"""

from itertools import permutations


def total_waktu(urutan, waktu):
    """Menghitung total waktu di dalam sistem T untuk suatu urutan.

    Parameter:
        urutan : list[int] — indeks pelanggan sesuai urutan pelayanan.
        waktu  : list — waktu pelayanan tiap pelanggan.

    Mengembalikan total T.
    """
    kumulatif = 0
    total = 0
    for i in urutan:
        kumulatif += waktu[i]
        total += kumulatif
    return total


def jadwal_greedy(waktu):
    """Menjadwalkan pelanggan secara greedy: waktu pelayanan terkecil
    dulu. Mengembalikan (urutan_indeks, T)."""
    urutan = sorted(range(len(waktu)), key=lambda i: waktu[i])
    return urutan, total_waktu(urutan, waktu)


if __name__ == "__main__":
    print("=== Minimisasi Waktu di dalam Sistem — Greedy ===\n")

    # Demo dari slide: t = [5, 10, 3] untuk pelanggan 1, 2, 3.
    t = [5, 10, 3]
    print(f"Waktu pelayanan: pelanggan 1 = {t[0]}, pelanggan 2 = {t[1]}, "
          f"pelanggan 3 = {t[2]}\n")

    urutan, total = jadwal_greedy(t)
    # Tampilkan nomor pelanggan (1-based).
    urutan_pelanggan = [i + 1 for i in urutan]
    print("Strategi greedy (waktu pelayanan terkecil dulu):")
    print(f"  Urutan pelayanan : {urutan_pelanggan}")
    # Uraian perhitungan T.
    kumulatif = 0
    rincian = []
    for i in urutan:
        kumulatif += t[i]
        rincian.append(str(kumulatif))
    print(f"  T = {' + '.join(rincian)} = {total}")
    print(f"  -> T = {total} (optimal)")

    # Bukti dengan enumerasi semua permutasi.
    print("\nSemua permutasi beserta nilai T-nya:")
    hasil_permutasi = []
    for perm in permutations(range(len(t))):
        nilai_t = total_waktu(list(perm), t)
        hasil_permutasi.append((nilai_t, [i + 1 for i in perm]))
    hasil_permutasi.sort()
    for nilai_t, perm in hasil_permutasi:
        tanda = "  <-- minimum (greedy)" if nilai_t == total else ""
        print(f"  Urutan {perm}: T = {nilai_t}{tanda}")
    print(f"\nNilai T minimum dari semua permutasi = "
          f"{min(n for n, _ in hasil_permutasi)}")
    print("Terbukti: greedy (urut menaik) menghasilkan T minimum.")
