"""Serangan Kunci DES 56-bit (Bukan Serangan Sungguhan)
====================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Contoh slide: berapa lama exhaustive key search terhadap DES
(kunci 56-bit) bila 1 kunci dicoba per detik?

Jumlah kombinasi kunci = 2^56 = 72.057.594.037.927.936.
Waktu = 2^56 detik = 2.284.931.317 tahun (sekitar 2,28 miliar tahun).

PERHATIAN: file ini HANYA menghitung dan menampilkan angka-angka
tersebut. Serangan exhaustive key search yang nyata TIDAK MUNGKIN
dijalankan di sini -- waktunya miliaran tahun -- dan tidak ada
kunci, password, atau percobaan pembobolan apa pun dalam file ini.

Kompleksitas waktu: O(2^56) -- inilah inti pelajaran brute force:
ruang pencarian eksponensial membuat exhaustive search tidak layak.
"""


def hitung_serangan_kunci(panjang_kunci_bit=56, kunci_per_detik=1):
    """Kembalikan (jumlah_kunci, waktu_detik, waktu_tahun)."""
    jumlah_kunci = 2 ** panjang_kunci_bit
    waktu_detik = jumlah_kunci / kunci_per_detik
    # Slide memakai 1 tahun = 365 hari.
    detik_per_tahun = 365 * 24 * 60 * 60
    waktu_tahun = waktu_detik / detik_per_tahun
    return jumlah_kunci, waktu_detik, waktu_tahun


if __name__ == "__main__":
    jumlah, detik, tahun = hitung_serangan_kunci(56, 1)
    print("Exhaustive key search DES (kunci 56-bit):")
    print(f"  Jumlah kombinasi kunci : 2^56 = {jumlah:,}")
    print(f"  Kecepatan              : 1 kunci per detik")
    print(f"  Waktu yang dibutuhkan  : {detik:,.0f} detik")
    print(f"                         = {int(tahun):,} tahun "
          f"(~{tahun / 1e9:.2f} miliar tahun)")
    print("\nKesimpulan: exhaustive search atas 2^56 kunci tidak "
          "mungkin dijalankan -- ini contoh perhitungan saja.")
