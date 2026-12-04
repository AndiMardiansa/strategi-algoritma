# Integer (0/1) Knapsack — Greedy
# Tiga strategi greedy: by profit, by weight, by density (p/w).
# Ketiganya TIDAK dijamin optimal -- bandingkan dengan brute force.
# Kompleksitas greedy: O(n log n). Optimal (brute force): O(2^n).

print("=== Integer (0/1) Knapsack — Greedy ===\n")

print("Contoh 7:")
objek = [(6, 12), (5, 15), (10, 50), (5, 10)]
K = 16
n = len(objek)
print("  Objek (bobot, profit): " + str(objek))
print("  Kapasitas K = " + str(K))

# Greedy by profit (profit terbesar dulu)
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][1] > objek[urutan[i]][1]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by profit : X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Greedy by weight (bobot terkecil dulu)
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][0] < objek[urutan[i]][0]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by weight : X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Greedy by density (profit per satuan bobot terbesar dulu)
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][1] / objek[urutan[j]][0] > objek[urutan[i]][1] / objek[urutan[i]][0]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by density: X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Optimal dengan brute force (coba semua kombinasi 0/1)
x_terbaik = [0, 0, 0, 0]
bobot_terbaik = 0
profit_terbaik = 0
for mask in range(2 ** n):
    bobot = 0
    profit = 0
    x = [0, 0, 0, 0]
    for i in range(n):
        if mask & (1 << i):
            bobot = bobot + objek[i][0]
            profit = profit + objek[i][1]
            x[i] = 1
    if bobot <= K and profit > profit_terbaik:
        x_terbaik = x
        bobot_terbaik = bobot
        profit_terbaik = profit
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x_terbaik[i])
teks_x = teks_x + ")"
print("  Optimal (brute force): X = " + teks_x + ", bobot = " + str(bobot_terbaik) + ", profit = " + str(profit_terbaik))

print()
print("  -> Contoh 7: by profit dan by density mencapai optimal (profit 65), by weight gagal (profit 37).")

print("\nContoh 8:")
objek = [(100, 40), (50, 35), (45, 18), (20, 4), (10, 10), (5, 2)]
K = 100
n = len(objek)
print("  Objek (bobot, profit): " + str(objek))
print("  Kapasitas K = " + str(K))

# Greedy by profit
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][1] > objek[urutan[i]][1]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by profit : X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Greedy by weight
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][0] < objek[urutan[i]][0]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by weight : X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Greedy by density
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][1] / objek[urutan[j]][0] > objek[urutan[i]][1] / objek[urutan[i]][0]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0, 0, 0, 0]
bobot = 0
profit = 0
for i in urutan:
    if bobot + objek[i][0] <= K:
        x[i] = 1
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x[i])
teks_x = teks_x + ")"
print("  Greedy by density: X = " + teks_x + ", bobot = " + str(bobot) + ", profit = " + str(profit))

# Optimal dengan brute force
x_terbaik = [0, 0, 0, 0, 0, 0]
bobot_terbaik = 0
profit_terbaik = 0
for mask in range(2 ** n):
    bobot = 0
    profit = 0
    x = [0, 0, 0, 0, 0, 0]
    for i in range(n):
        if mask & (1 << i):
            bobot = bobot + objek[i][0]
            profit = profit + objek[i][1]
            x[i] = 1
    if bobot <= K and profit > profit_terbaik:
        x_terbaik = x
        bobot_terbaik = bobot
        profit_terbaik = profit
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    teks_x = teks_x + str(x_terbaik[i])
teks_x = teks_x + ")"
print("  Optimal (brute force): X = " + teks_x + ", bobot = " + str(bobot_terbaik) + ", profit = " + str(profit_terbaik))

print()
print("  -> Contoh 8: KETIGA strategi gagal (profit terbaik greedy hanya 51, sedangkan optimal 55).")
print("  Catatan: vektor optimal hasil brute force adalah (0, 1, 1, 0, 0, 1) — objek 2, 3, dan 6 — dengan bobot 50+45+5 = 100 dan profit 35+18+2 = 55. Vektor (0, 1, 1, 0, 0, 0) yang tertulis di slide hanya memberi bobot 95 dan profit 53, jadi angka 1 terakhir tampaknya terlewat di slide.")
