# Exhaustive Key Search / Serangan Kunci (Brute Force)
# Ide: hitung semua kombinasi kunci DES 56-bit (2^56), lalu bagi
# dengan kecepatan percobaan untuk memperkirakan waktunya.
# Ini hanya perhitungan -- tidak ada serangan sungguhan.
# Catatan: exhaustive search sebenarnya tidak "brute force" dalam
# arti menguji semua kemungkinan? Justru ya: 2^56 kunci dicoba
# satu per satu. Di sini kita hitung saja berapa lama itu.

panjang_kunci_bit = 56
kunci_per_detik = 1

jumlah_kunci = 2 ** panjang_kunci_bit
waktu_detik = jumlah_kunci / kunci_per_detik
detik_per_tahun = 365 * 24 * 60 * 60
waktu_tahun = waktu_detik / detik_per_tahun

print("Exhaustive key search DES (kunci 56-bit):")
print("  Jumlah kombinasi kunci : 2^56 = " + format(jumlah_kunci, ","))
print("  Kecepatan              : 1 kunci per detik")
print("  Waktu yang dibutuhkan  : " + format(waktu_detik, ",.0f") + " detik")
print("                         = " + format(int(waktu_tahun), ",") + " tahun (~" + format(waktu_tahun / 1e9, ".2f") + " miliar tahun)")

print()
print("Kesimpulan: exhaustive search atas 2^56 kunci tidak mungkin dijalankan -- ini contoh perhitungan saja.")
