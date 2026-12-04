# Maximum Subarray (Brute Force)
# Ide: coba semua pasangan indeks (i, j), jumlahkan elemen
# a[i]..a[j], dan simpan jumlah terbesar beserta indeksnya.
# Kompleksitas waktu O(n^2).

data = [-2, 11, -4, 13, -5, 2, -1, 3]

jumlah_maks = 0
awal_terbaik = -1
akhir_terbaik = -1
for i in range(len(data)):
    jumlah = 0
    for j in range(i, len(data)):
        jumlah = jumlah + data[j]
        if jumlah > jumlah_maks:
            jumlah_maks = jumlah
            awal_terbaik = i
            akhir_terbaik = j

print("Data:", data)
print("Jumlah maksimum: " + str(jumlah_maks) + ", indeks " + str(awal_terbaik) + ".." + str(akhir_terbaik) + ", sub-larik: " + str(data[awal_terbaik:akhir_terbaik + 1]))

print()
data_negatif = [-5, -2, -8]

jumlah_maks2 = 0
for i in range(len(data_negatif)):
    jumlah = 0
    for j in range(i, len(data_negatif)):
        jumlah = jumlah + data_negatif[j]
        if jumlah > jumlah_maks2:
            jumlah_maks2 = jumlah

print("Data:", data_negatif)
print("Jumlah maksimum:", jumlah_maks2)
