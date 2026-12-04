# Pencocokan String Brute Force (Brute Force String Matching)
# Ide: sejajarkan pattern di awal teks, bandingkan karakter demi
# karakter dari kiri ke kanan. Jika ada yang tidak cocok, geser
# pattern 1 karakter ke kanan dan ulangi.
# Kompleksitas waktu O(mn), m = panjang pattern, n = panjang teks.

# Cari "NOT" di "NOBODY NOTICED HIM"
teks = "NOBODY NOTICED HIM"
pola = "NOT"
hasil = -1
n = len(teks)
m = len(pola)
for i in range(n - m + 1):
    j = 0
    while j < m and teks[i + j] == pola[j]:
        j = j + 1
    if j == m:
        hasil = i
        break
print(hasil)

# Cari "001011" di "10010101001011110101010001"
teks = "10010101001011110101010001"
pola = "001011"
hasil = -1
n = len(teks)
m = len(pola)
for i in range(n - m + 1):
    j = 0
    while j < m and teks[i + j] == pola[j]:
        j = j + 1
    if j == m:
        hasil = i
        break
print(hasil)

# Cari "XYZ" di "NOBODY NOTICED HIM" (tidak ada)
teks = "NOBODY NOTICED HIM"
pola = "XYZ"
hasil = -1
n = len(teks)
m = len(pola)
for i in range(n - m + 1):
    j = 0
    while j < m and teks[i + j] == pola[j]:
        j = j + 1
    if j == m:
        hasil = i
        break
print(hasil)
