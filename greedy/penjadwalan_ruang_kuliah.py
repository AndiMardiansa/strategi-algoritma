"""
Penjadwalan Ruang Kuliah Minimum (Interval Partitioning) — Greedy
==================================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy (Soal Latihan 2)

Masalah: ada n mata kuliah, masing-masing dengan waktu mulai s[i]
dan waktu selesai f[i]. Satu ruang hanya dapat dipakai satu kuliah
pada satu waktu. Cari jumlah ruang MINIMUM yang dibutuhkan agar
semua kuliah dapat dijadwalkan, beserta pembagian kuliah ke
ruang-ruangnya.

Strategi greedy sesuai slide:
    (i)   Urutkan mata kuliah berdasarkan waktu mulai menaik
          (bila mulai sama, yang selesai lebih awal didahulukan).
    (ii)  Mulai dengan ruang k = 1.
    (iii) Assign kuliah ke ruang k bila waktu mulainya >= waktu
          selesai kuliah terakhir di ruang itu; bila tidak cocok
          di ruang mana pun yang sudah ada, buka ruang baru.
    (iv)  Bila masih ada kuliah tersisa, ulangi langkah (iii).

    Dalam implementasi di bawah, tiap kuliah (dalam urutan mulai
    menaik) ditempatkan ke ruang PERTAMA yang waktu selesai
    terakhirnya <= waktu mulai kuliah tersebut; bila tidak ada,
    dibuka ruang baru.

Kompleksitas waktu:
    O(n log n) bila pengurutan diperhitungkan (proses penempatan
    sendiri O(n * k) dengan k = banyak ruang; dapat dipercepat
    menjadi O(n log n) dengan heap untuk mencari ruang yang
    paling cepat kosong).

Kapan greedy optimal / tidak optimal:
    - OPTIMAL: strategi ini selalu menghasilkan jumlah ruang
      minimum. Jumlah ruang yang dipakai sama dengan banyaknya
      kuliah yang tumpang tindih pada satu waktu (kedalaman
      maksimum interval) — batas bawah yang tidak mungkin
      dilampaui, dan greedy mencapainya.

Hanya memakai Python standard library.
"""


def jadwal_ruang(kuliah):
    """Menjadwalkan mata kuliah ke ruang sesedikit mungkin.

    Parameter:
        kuliah : list[tuple] — tiap elemen (mulai, selesai).

    Mengembalikan:
        list[list[tuple]] — daftar ruang; tiap ruang berisi daftar
        (mulai, selesai) yang dijadwalkan di ruang itu, terurut
        berdasarkan waktu mulai.
    """
    # (i) Urutkan berdasarkan waktu mulai menaik; bila mulai sama,
    #     yang selesai lebih awal didahulukan.
    terurut = sorted(kuliah, key=lambda k: (k[0], k[1]))
    ruang = []  # tiap ruang = list kuliah; kuliah terakhir = yang
    #           paling akhir selesai di ruang itu.
    for k in terurut:
        ditempatkan = False
        # (iii) Cari ruang pertama yang sudah kosong saat k dimulai.
        for r in ruang:
            if k[0] >= r[-1][1]:
                r.append(k)
                ditempatkan = True
                break
        if not ditempatkan:
            # Tidak ada ruang yang cocok -> buka ruang baru.
            ruang.append([k])
    return ruang


if __name__ == "__main__":
    print("=== Penjadwalan Ruang Kuliah Minimum — Greedy ===\n")

    # Soal Latihan 2: n = 10, (s, f).
    kuliah = [
        (5, 6), (4, 7), (2, 5), (1, 4), (3, 7),
        (8, 10), (7, 8), (1, 3), (6, 9), (5, 8),
    ]
    print(f"n = {len(kuliah)} mata kuliah (mulai, selesai):")
    print(f"  {kuliah}")
    print("\nDiurutkan berdasarkan waktu mulai menaik:")
    print(f"  {sorted(kuliah, key=lambda k: (k[0], k[1]))}")

    ruang = jadwal_ruang(kuliah)
    print(f"\nJumlah ruang minimum: {len(ruang)}")
    for i, r in enumerate(ruang, start=1):
        isi = ", ".join(f"({s},{f})" for s, f in r)
        print(f"  Ruang k{i} = [{isi}]")

    print("\n  -> Sesuai hasil yang diharapkan: 4 ruang,")
    print("     k1=[(1,3),(3,7),(7,8),(8,10)], k2=[(1,4),(4,7)],")
    print("     k3=[(2,5),(5,6),(6,9)], k4=[(5,8)].")
