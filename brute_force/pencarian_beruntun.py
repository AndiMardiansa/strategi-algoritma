# Pencarian Beruntun / Sequential Search (Brute Force)
# Ide: bandingkan x dengan tiap elemen dari awal sampai ketemu,
# atau sampai seluruh larik habis diperiksa. Kompleksitas O(n).

data = [4, 12, 23, 9, 21]
print("Data:", data)

# Cari 23
indeks = -1
for i in range(len(data)):
    if data[i] == 23:
        indeks = i
        break
print("Cari 23  -> indeks:", indeks)

# Cari 99 (tidak ada di data)
indeks = -1
for i in range(len(data)):
    if data[i] == 99:
        indeks = i
        break
print("Cari 99  -> indeks:", indeks)
