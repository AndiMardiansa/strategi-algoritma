# Anagram dengan Heuristik (Brute Force)
# Ide: anagram dicari dengan mencoba semua permutasi huruf dari
# sebuah kata, lalu memeriksa apakah hasilnya ada di kamus.
# Tanpa heuristik: semua huruf dipermutasi (5! = 120).
# Dengan heuristik: "ch" diperlakukan sebagai satu unit, jadi
# yang dipermutasi hanya 4 unit (4! = 24).
# Kompleksitas: O(n!) dengan n = jumlah unit yang dipermutasi.

from itertools import permutations

kamus = {"march", "charm", "match", "ranch"}
kata = "charm"

# Tanpa heuristik: permutasi semua huruf
hasil = []
jumlah_permutasi = 0
for perm in permutations(kata):
    jumlah_permutasi = jumlah_permutasi + 1
    kandidat = ""
    for huruf in perm:
        kandidat = kandidat + huruf
    if kandidat in kamus and kandidat != kata:
        hasil.append(kandidat)
print("Tanpa heuristik: " + str(jumlah_permutasi) + " permutasi diperiksa, anagram ditemukan: " + str(hasil))

# Dengan heuristik: "ch" dianggap satu unit
potongan = []
sisa = kata
while sisa:
    if sisa.startswith("ch"):
        potongan.append("ch")
        sisa = sisa[2:]
    else:
        potongan.append(sisa[0])
        sisa = sisa[1:]

hasil_h = []
jumlah_h = 0
for perm in permutations(potongan):
    jumlah_h = jumlah_h + 1
    kandidat = ""
    for unit in perm:
        kandidat = kandidat + unit
    if kandidat in kamus and kandidat != kata:
        hasil_h.append(kandidat)
print("Dengan heuristik 'ch' satu unit: " + str(jumlah_h) + " permutasi diperiksa, anagram ditemukan: " + str(hasil_h))

print()
print("Kata '" + kata + "' -> anagram di kamus: " + str(hasil_h))
