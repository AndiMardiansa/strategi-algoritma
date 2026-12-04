# Puzzle-8: Fungsi Heuristik (Brute Force)
# Ide: heuristik h(s) = jumlah ubin yang tidak berada di tempatnya
# (ubin 0/blank diabaikan). h dipakai untuk mengukur seberapa jauh
# suatu status dari status akhir. Kompleksitas O(9) per status.

status_akhir = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
status_awal = [[3, 2, 8], [1, 5, 4], [7, 6, 0]]

print("Status awal:")
for baris in status_awal:
    print(" ", baris)

# Hitung ubin yang salah tempat pada status awal
salah = 0
for baris in range(3):
    for kolom in range(3):
        nilai = status_awal[baris][kolom]
        if nilai != 0 and nilai != status_akhir[baris][kolom]:
            salah = salah + 1
print("h(status awal) =", salah)

print()
print("Status akhir:")
for baris in status_akhir:
    print(" ", baris)

# Hitung ubin yang salah tempat pada status akhir (hasilnya 0)
salah = 0
for baris in range(3):
    for kolom in range(3):
        nilai = status_akhir[baris][kolom]
        if nilai != 0 and nilai != status_akhir[baris][kolom]:
            salah = salah + 1
print("h(status akhir) =", salah)
