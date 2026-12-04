# Activity Selection / Pemilihan Aktivitas (Greedy)
# Ide: urutkan aktivitas berdasarkan waktu selesai paling awal,
# lalu ambil aktivitas yang tidak bertabrakan dengan yang sudah
# terpilih. Strategi ini OPTIMAL (terbukti di slide).
# Strategi lain (durasi tersingkat) TIDAK dijamin optimal.
# Kompleksitas: O(n log n) karena pengurutan.

print("=== Activity Selection — Greedy ===\n")

# Aktivitas sebagai (nama, mulai, selesai)
aktivitas = [
    (1, 1, 4),
    (2, 3, 5),
    (3, 4, 6),
    (4, 5, 7),
    (5, 3, 8),
    (6, 7, 9),
    (7, 10, 11),
    (8, 8, 12),
    (9, 8, 13),
    (10, 2, 14),
    (11, 13, 15),
]

print("Aktivitas (nama, mulai, selesai):")
for a in aktivitas:
    print("  " + str(a))

# Strategi 1: urutkan berdasarkan waktu selesai paling awal
terurut = []
for a in aktivitas:
    terurut.append(a)
for i in range(len(terurut)):
    for j in range(i + 1, len(terurut)):
        if terurut[j][2] < terurut[i][2]:
            temp = terurut[i]
            terurut[i] = terurut[j]
            terurut[j] = temp

terpilih1 = []
selesai_terakhir = 0
for a in terurut:
    if a[1] >= selesai_terakhir:
        terpilih1.append(a)
        selesai_terakhir = a[2]

nama_terpilih = []
for a in terpilih1:
    nama_terpilih.append(a[0])
teks_nama = ""
for i in range(len(nama_terpilih)):
    if i > 0:
        teks_nama = teks_nama + ", "
    teks_nama = teks_nama + str(nama_terpilih[i])

print("\nStrategi 1 — waktu selesai paling awal (OPTIMAL):")
print("  Terpilih: " + str(nama_terpilih) + " -> {" + teks_nama + "}")
print("  Banyak aktivitas: " + str(len(terpilih1)))
for a in terpilih1:
    print("    aktivitas " + str(a[0]) + ": " + str(a[1]) + " - " + str(a[2]))

# Strategi 2: urutkan berdasarkan durasi tersingkat, lalu waktu selesai
terurut = []
for a in aktivitas:
    terurut.append(a)
for i in range(len(terurut)):
    for j in range(i + 1, len(terurut)):
        durasi_j = terurut[j][2] - terurut[j][1]
        durasi_i = terurut[i][2] - terurut[i][1]
        if (durasi_j, terurut[j][2]) < (durasi_i, terurut[i][2]):
            temp = terurut[i]
            terurut[i] = terurut[j]
            terurut[j] = temp

terpilih2 = []
for a in terurut:
    # Karena urutan di sini berdasarkan durasi (bukan waktu selesai),
    # waktu selesai yang terpilih tidak monoton, jadi aktivitas baru
    # harus diperiksa terhadap SEMUA yang sudah terpilih.
    cocok = True
    for b in terpilih2:
        if a[1] < b[2] and b[1] < a[2]:
            cocok = False
    if cocok:
        terpilih2.append(a)

# Urutkan hasil berdasarkan waktu selesai supaya rapi
for i in range(len(terpilih2)):
    for j in range(i + 1, len(terpilih2)):
        if terpilih2[j][2] < terpilih2[i][2]:
            temp = terpilih2[i]
            terpilih2[i] = terpilih2[j]
            terpilih2[j] = temp

nama_terpilih2 = []
for a in terpilih2:
    nama_terpilih2.append(a[0])
teks_nama2 = ""
for i in range(len(nama_terpilih2)):
    if i > 0:
        teks_nama2 = teks_nama2 + ", "
    teks_nama2 = teks_nama2 + str(nama_terpilih2[i])

print("\nStrategi 2 — durasi tersingkat dulu:")
print("  Terpilih: {" + teks_nama2 + "}")
print("  Banyak aktivitas: " + str(len(terpilih2)))
for a in terpilih2:
    print("    aktivitas " + str(a[0]) + ": " + str(a[1]) + " - " + str(a[2]) + " (durasi " + str(a[2] - a[1]) + ")")

print()
print("  Catatan: pada contoh ini kedua strategi sama-sama menghasilkan 5 aktivitas,")
print("  tetapi strategi durasi tersingkat TIDAK dijamin optimal secara umum.")
