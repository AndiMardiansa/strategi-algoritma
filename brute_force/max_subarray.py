"""Sub-sequence Maksimum / Maximum Subarray (Soal UTS 2014)
========================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: dari sebuah larik, cari sub-larik kontigu (berurutan) dengan
jumlah terbesar. Jika semua elemen negatif, hasil 0 sesuai definisi
pada slide (sub-larik kosong dianggap berjumlah 0).

Cara brute force: enumerasi semua pasangan (i, j) sebagai awal dan
akhir sub-larik, hitung jumlah a[i..j], ambil yang maksimum.

Kompleksitas waktu: O(n^2) -- ada n(n+1)/2 sub-larik, dan dengan
penjumlahan kumulatif tiap sub-larik dihitung dalam O(1) amortisasi
(bila dihitung naif per elemen, O(n^3)).
"""


def max_subarray(a):
    """Kembalikan (jumlah_maks, indeks_awal, indeks_akhir).

    Jika semua elemen negatif, kembalikan (0, -1, -1) sesuai definisi
    slide.
    """
    n = len(a)
    jumlah_maks = 0
    awal_terbaik = -1
    akhir_terbaik = -1
    for i in range(n):
        jumlah = 0
        for j in range(i, n):
            jumlah += a[j]  # jumlah a[i..j] dibangun bertahap
            if jumlah > jumlah_maks:
                jumlah_maks = jumlah
                awal_terbaik = i
                akhir_terbaik = j
    return jumlah_maks, awal_terbaik, akhir_terbaik


if __name__ == "__main__":
    data = [-2, 11, -4, 13, -5, 2, -1, 3]
    jumlah, awal, akhir = max_subarray(data)
    print("Data:", data)
    print(f"Jumlah maksimum: {jumlah}, indeks {awal}..{akhir}, "
          f"sub-larik: {data[awal:akhir + 1]}")

    data_negatif = [-5, -2, -8]
    print("\nData:", data_negatif)
    print("Jumlah maksimum:", max_subarray(data_negatif)[0])
