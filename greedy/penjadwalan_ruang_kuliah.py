# Penjadwalan Ruang Kuliah Minimum — Greedy
# Ide: urutkan mata kuliah berdasarkan waktu mulai menaik, lalu
# tempatkan tiap mata kuliah di ruang pertama yang sudah kosong
# (kuliah terakhir di ruang itu selesai sebelum kuliah ini mulai).
# Bila tidak ada ruang yang kosong, buka ruang baru.
# Kompleksitas: O(n log n + n*k) dengan k = jumlah ruang.

print("=== Penjadwalan Ruang Kuliah Minimum — Greedy ===\n")

# Mata kuliah sebagai (mulai, selesai)
kuliah = [(5, 6), (4, 7), (2, 5), (1, 4), (3, 7), (8, 10), (7, 8), (1, 3), (6, 9), (5, 8)]

print("n = " + str(len(kuliah)) + " mata kuliah (mulai, selesai):")
print("  " + str(kuliah))

# Urutkan berdasarkan waktu mulai menaik (lalu waktu selesai)
terurut = []
for k in kuliah:
    terurut.append(k)
for i in range(len(terurut)):
    for j in range(i + 1, len(terurut)):
        if terurut[j] < terurut[i]:
            temp = terurut[i]
            terurut[i] = terurut[j]
            terurut[j] = temp

print("\nDiurutkan berdasarkan waktu mulai menaik:")
print("  " + str(terurut))

ruang = []
for mulai, selesai in terurut:
    ditaruh = False
    for r in ruang:
        if r[-1][1] <= mulai:
            r.append((mulai, selesai))
            ditaruh = True
            break
    if not ditaruh:
        ruang.append([(mulai, selesai)])

print("\nJumlah ruang minimum: " + str(len(ruang)))
for i in range(len(ruang)):
    teks = ""
    for s, f in ruang[i]:
        if teks:
            teks = teks + ", "
        teks = teks + "(" + str(s) + "," + str(f) + ")"
    print("  Ruang k" + str(i + 1) + " = [" + teks + "]")

print()
print("  -> Sesuai hasil yang diharapkan: 4 ruang,")
print("     k1=[(1,3),(3,7),(7,8),(8,10)], k2=[(1,4),(4,7)],")
print("     k3=[(2,5),(5,6),(6,9)], k4=[(5,8)].")
