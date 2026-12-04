"""Persoalan Partisi (Brute Force)
================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: bagi sekumpulan bilangan bulat positif menjadi dua himpunan
bagian yang disjoint (tidak beririsan) dan gabungannya sama dengan
himpunan semula, sedemikian sehingga jumlah kedua himpunan sama.

Cara brute force: misalkan total = jumlah semua bilangan. Jika total
ganjil, jelas tidak ada solusi. Jika total genap, cari himpunan
bagian yang jumlahnya = total/2 dengan enumerasi semua subset
(2^n himpunan bagian). Sisanya otomatis menjadi himpunan kedua.

Kompleksitas waktu: O(n * 2^n) -- ada 2^n subset, tiap subset butuh
O(n) untuk menjumlahkan anggotanya.
"""


from itertools import product


def partisi(bilangan):
    """Kembalikan (himpunan1, himpunan2) dengan jumlah sama,
    atau None bila tidak ada."""
    total = sum(bilangan)
    if total % 2 == 1:
        return None  # total ganjil -> mustahil dibagi rata
    target = total // 2
    n = len(bilangan)
    # Enumerasi semua himpunan bagian sebagai vektor biner
    # (0/1 per elemen), diurutkan seperti bilangan biner.
    for kombinasi in product([0, 1], repeat=n):
        if sum(bilangan[i] * kombinasi[i] for i in range(n)) == target:
            himpunan1 = [bilangan[i] for i in range(n) if kombinasi[i]]
            himpunan2 = [bilangan[i] for i in range(n)
                         if not kombinasi[i]]
            # Urutkan pasangan agar himpunan yang memuat elemen
            # terkecil tampil pertama (deterministik).
            return sorted([himpunan1, himpunan2], key=lambda h: h[0])
    return None


if __name__ == "__main__":
    data = [3, 8, 4, 6, 1, 2]
    hasil = partisi(data)
    print(f"{data} (total {sum(data)}) -> {hasil}", end="")
    if hasil:
        print(f"  (jumlah {sum(hasil[0])} dan {sum(hasil[1])})")
    else:
        print()

    tanpa_solusi = [1, 2, 3, 4, 5]
    print(f"{tanpa_solusi} (total {sum(tanpa_solusi)}, ganjil) ->",
          partisi(tanpa_solusi))
