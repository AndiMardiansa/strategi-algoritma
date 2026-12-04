"""
Activity Selection — Algoritma Greedy
=====================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: diberikan n aktivitas, masing-masing dengan waktu mulai s
dan waktu selesai f. Pilih himpunan aktivitas sebanyak-banyaknya
sedemikian sehingga tidak ada dua aktivitas yang tumpang tindih
(saling lepas).

Strategi greedy (yang terbukti optimal):
    Urutkan aktivitas berdasarkan waktu selesai menaik, lalu pilih
    aktivitas bila waktu mulainya >= waktu selesai aktivitas terakhir
    yang sudah dipilih.

    Intuisi: aktivitas yang paling cepat selesai menyisakan waktu
    paling banyak untuk aktivitas-aktivitas berikutnya.

Kompleksitas waktu:
    O(n log n), didominasi pengurutan berdasarkan waktu selesai.

Kapan greedy optimal / tidak optimal:
    - OPTIMAL untuk strategi "waktu selesai paling awal" di atas.
      Ini adalah salah satu contoh klasik greedy yang selalu optimal
      (dapat dibuktikan dengan argumen pertukaran/exchange argument).
    - TIDAK SELALU OPTIMAL untuk strategi lain, misalnya "durasi
      tersingkat dulu" (lihat fungsi activity_selection_durasi_
      tersingkat): pada contoh slide strategi ini memang masih
      menghasilkan 5 aktivitas, tetapi secara umum ia dapat gagal
      menghasilkan himpunan maksimum.

Hanya memakai Python standard library.
"""


def activity_selection(aktivitas):
    """Memilih aktivitas sebanyak-banyaknya (strategi waktu selesai
    paling awal — strategi yang optimal).

    Parameter:
        aktivitas : list[tuple] — tiap elemen (nama, mulai, selesai).

    Mengembalikan:
        list[tuple] — aktivitas terpilih, terurut berdasarkan waktu
        selesai menaik.
    """
    # Urutkan berdasarkan waktu selesai menaik.
    terurut = sorted(aktivitas, key=lambda a: a[2])
    terpilih = []
    selesai_terakhir = float("-inf")
    for nama, mulai, selesai in terurut:
        # Pilih bila tidak tumpang tindih dengan yang terakhir dipilih.
        if mulai >= selesai_terakhir:
            terpilih.append((nama, mulai, selesai))
            selesai_terakhir = selesai
    return terpilih


def _kompatibel(aktivitas_baru, terpilih):
    """Memeriksa apakah aktivitas_baru tumpang tindih dengan salah
    satu aktivitas yang sudah terpilih."""
    _, mulai, selesai = aktivitas_baru
    for _, m, s in terpilih:
        # Tumpang tindih bila intervalnya beririsan.
        if mulai < s and m < selesai:
            return False
    return True


def activity_selection_durasi_tersingkat(aktivitas):
    """Strategi kedua dari slide: pilih aktivitas berdurasi tersingkat
    dulu, lalu ambil berikutnya bila tidak tumpang tindih dengan yang
    sudah dipilih.

    Karena pengurutan di sini berdasarkan durasi (bukan waktu selesai),
    waktu selesai aktivitas terpilih tidak monoton, sehingga pemeriksaan
    kompatibilitas harus dilakukan terhadap SEMUA aktivitas yang sudah
    terpilih, bukan hanya yang terakhir.

    Strategi ini TIDAK dijamin optimal secara umum.
    """
    # Urutkan berdasarkan durasi menaik; bila sama, yang selesai lebih
    # awal didahulukan.
    terurut = sorted(aktivitas, key=lambda a: (a[2] - a[1], a[2]))
    terpilih = []
    for a in terurut:
        if _kompatibel(a, terpilih):
            terpilih.append(a)
    # Kembalikan terurut berdasarkan waktu selesai agar mudah dibaca.
    return sorted(terpilih, key=lambda a: a[2])


if __name__ == "__main__":
    print("=== Activity Selection — Greedy ===\n")

    # 11 aktivitas dari slide: (nama, mulai, selesai).
    aktivitas = [
        (1, 1, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 3, 8),
        (6, 7, 9), (7, 10, 11), (8, 8, 12), (9, 8, 13),
        (10, 2, 14), (11, 13, 15),
    ]
    print("Aktivitas (nama, mulai, selesai):")
    for a in aktivitas:
        print(f"  {a}")

    # Strategi 1: waktu selesai paling awal (optimal).
    hasil1 = activity_selection(aktivitas)
    print("\nStrategi 1 — waktu selesai paling awal (OPTIMAL):")
    print(f"  Terpilih: {[a[0] for a in hasil1]} "
          f"-> {{{', '.join(str(a[0]) for a in hasil1)}}}")
    print(f"  Banyak aktivitas: {len(hasil1)}")
    for a in hasil1:
        print(f"    aktivitas {a[0]}: {a[1]} - {a[2]}")

    # Strategi 2: durasi tersingkat dulu.
    hasil2 = activity_selection_durasi_tersingkat(aktivitas)
    print("\nStrategi 2 — durasi tersingkat dulu:")
    print(f"  Terpilih: {{{', '.join(str(a[0]) for a in hasil2)}}}")
    print(f"  Banyak aktivitas: {len(hasil2)}")
    for a in hasil2:
        print(f"    aktivitas {a[0]}: {a[1]} - {a[2]} "
              f"(durasi {a[2] - a[1]})")
    print("\n  Catatan: pada contoh ini kedua strategi sama-sama "
          "menghasilkan 5 aktivitas,")
    print("  tetapi strategi durasi tersingkat TIDAK dijamin optimal "
          "secara umum.")
