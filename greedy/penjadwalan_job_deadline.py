# Penjadwalan Job dengan Deadline (Greedy)
# Ide: periksa job dari profit terbesar. Terima job bila himpunan
# job yang sudah diterima ditambah job ini masih layak dijadwalkan
# (deadline ke-i setelah diurutkan menaik harus >= i).
# Setelah himpunan J didapat, tiap job ditempatkan di slot kosong
# paling akhir sebelum deadlinenya. Strategi ini OPTIMAL.
# Kompleksitas: O(n log n).

print("=== Penjadwalan Job dengan Deadline — Greedy ===\n")

# Job sebagai (nama, deadline, profit)
job = [(1, 2, 50), (2, 1, 10), (3, 2, 15), (4, 1, 30)]

print("Job (nama, deadline, profit):")
for nama, deadline, profit in job:
    print("  Job " + str(nama) + ": deadline = " + str(deadline) + ", profit = " + str(profit))

# Urutkan job berdasarkan profit menurun
urutan = []
for i in range(len(job)):
    urutan.append(i)
for i in range(len(urutan)):
    for j in range(i + 1, len(urutan)):
        if job[urutan[j]][2] > job[urutan[i]][2]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp

teks_urutan = ""
for k in range(len(urutan)):
    if k > 0:
        teks_urutan = teks_urutan + ", "
    nama = job[urutan[k]][0]
    profit = job[urutan[k]][2]
    teks_urutan = teks_urutan + "Job " + str(nama) + " (" + str(profit) + ")"
print("\nUrutan pemeriksaan (profit menurun): " + teks_urutan)

print()
terpilih = []
for k in urutan:
    nama = job[k][0]
    deadline = job[k][1]
    profit = job[k][2]
    # Periksa apakah J gabung job ini masih layak: urutkan deadline
    # menaik, lalu deadline ke-i (1-based) harus >= i.
    deadline_gabung = []
    for j in terpilih:
        deadline_gabung.append(j[1])
    deadline_gabung.append(deadline)
    for i in range(len(deadline_gabung)):
        for j in range(i + 1, len(deadline_gabung)):
            if deadline_gabung[j] < deadline_gabung[i]:
                temp = deadline_gabung[i]
                deadline_gabung[i] = deadline_gabung[j]
                deadline_gabung[j] = temp
    layak = True
    for i in range(len(deadline_gabung)):
        if deadline_gabung[i] < i + 1:
            layak = False
    if layak:
        terpilih.append(job[k])
        teks_j = "{"
        for i in range(len(terpilih)):
            if i > 0:
                teks_j = teks_j + ", "
            teks_j = teks_j + str(terpilih[i][0])
        teks_j = teks_j + "}"
        print("  Job " + str(nama) + " (profit " + str(profit) + ", deadline " + str(deadline) + "): DITERIMA — J = " + teks_j)
    else:
        print("  Job " + str(nama) + " (profit " + str(profit) + ", deadline " + str(deadline) + "): DITOLAK — J gabung job " + str(nama) + " tidak layak")

print()
# Himpunan terpilih diurutkan berdasarkan nama
terpilih_urut = []
for j in terpilih:
    terpilih_urut.append(j)
for i in range(len(terpilih_urut)):
    for j in range(i + 1, len(terpilih_urut)):
        if terpilih_urut[j][0] < terpilih_urut[i][0]:
            temp = terpilih_urut[i]
            terpilih_urut[i] = terpilih_urut[j]
            terpilih_urut[j] = temp
teks_j = "{"
for i in range(len(terpilih_urut)):
    if i > 0:
        teks_j = teks_j + ", "
    teks_j = teks_j + str(terpilih_urut[i][0])
teks_j = teks_j + "}"
print("Himpunan job terpilih J = " + teks_j)
total_profit = 0
for j in terpilih:
    total_profit = total_profit + j[2]
print("Total profit = " + str(total_profit))

# Susun jadwal: tiap job ditempatkan di slot kosong paling akhir
# sebelum deadlinenya. Urutkan job terpilih berdasarkan deadline.
terpilih_deadline = []
for j in terpilih:
    terpilih_deadline.append(j)
for i in range(len(terpilih_deadline)):
    for j in range(i + 1, len(terpilih_deadline)):
        if terpilih_deadline[j][1] < terpilih_deadline[i][1]:
            temp = terpilih_deadline[i]
            terpilih_deadline[i] = terpilih_deadline[j]
            terpilih_deadline[j] = temp
deadline_maks = 0
for j in terpilih:
    if j[1] > deadline_maks:
        deadline_maks = j[1]
slot = []
for i in range(deadline_maks + 1):
    slot.append(None)
for nama, deadline, profit in terpilih_deadline:
    s = deadline
    while s >= 1 and slot[s] is not None:
        s = s - 1
    if s >= 1:
        slot[s] = nama
print("Jadwal per slot:")
for s in range(1, deadline_maks + 1):
    print("  Slot " + str(s) + ": Job " + str(slot[s]))

print()
print("  -> Job 3 dan Job 2 ditolak karena J gabung mereka tidak layak (deadline maksimum hanya 2, tidak cukup untuk 3 job).")
