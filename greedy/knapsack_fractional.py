# Fractional Knapsack — Greedy
# Beda dengan 0/1 knapsack: di sini objek boleh diambil sebagian
# (fraksi). Strategi greedy by density (profit per satuan bobot)
# SELALU optimal untuk fractional knapsack.
# Kompleksitas: O(n log n) karena pengurutan.

from fractions import Fraction

print("=== Fractional Knapsack — Greedy ===\n")

print("Contoh 9:")
objek = [(18, 25), (15, 24), (10, 15)]
K = 20
n = len(objek)
print("  Objek (bobot, profit): " + str(objek))
print("  Kapasitas K = " + str(K))

teks_density = ""
for i in range(n):
    if i > 0:
        teks_density = teks_density + "; "
    d = objek[i][1] / objek[i][0]
    teks_d = format(d, ".2f").rstrip("0").rstrip(".").replace(".", ",")
    teks_density = teks_density + "objek " + str(i + 1) + " = " + str(objek[i][1]) + "/" + str(objek[i][0]) + " = " + teks_d
print("  Density p/w: " + teks_density)

# Greedy by density (profit per bobot terbesar dulu)
urutan = []
for i in range(n):
    urutan.append(i)
for i in range(n):
    for j in range(i + 1, n):
        if objek[urutan[j]][1] / objek[urutan[j]][0] > objek[urutan[i]][1] / objek[urutan[i]][0]:
            temp = urutan[i]
            urutan[i] = urutan[j]
            urutan[j] = temp
x = [0, 0, 0]
sisa = K
bobot = 0
profit = 0
for i in urutan:
    if sisa <= 0:
        break
    if objek[i][0] <= sisa:
        x[i] = 1
        sisa = sisa - objek[i][0]
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
    else:
        fraksi = sisa / objek[i][0]
        x[i] = fraksi
        bobot = bobot + sisa
        profit = profit + fraksi * objek[i][1]
        sisa = 0
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    nilai = x[i]
    pecahan = Fraction(nilai).limit_denominator(100)
    if pecahan.denominator == 1:
        teks_x = teks_x + str(pecahan.numerator)
    else:
        teks_x = teks_x + str(pecahan.numerator) + "/" + str(pecahan.denominator)
teks_x = teks_x + ")"
print()
print("  Greedy by density: X = " + teks_x + ", bobot = " + format(bobot, "g") + ", profit = " + str(profit) + "  <-- OPTIMAL (greedy by density selalu optimal)")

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
x = [0, 0, 0]
sisa = K
bobot = 0
profit = 0
for i in urutan:
    if sisa <= 0:
        break
    if objek[i][0] <= sisa:
        x[i] = 1
        sisa = sisa - objek[i][0]
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
    else:
        fraksi = sisa / objek[i][0]
        x[i] = fraksi
        bobot = bobot + sisa
        profit = profit + fraksi * objek[i][1]
        sisa = 0
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    nilai = x[i]
    pecahan = Fraction(nilai).limit_denominator(100)
    if pecahan.denominator == 1:
        teks_x = teks_x + str(pecahan.numerator)
    else:
        teks_x = teks_x + str(pecahan.numerator) + "/" + str(pecahan.denominator)
teks_x = teks_x + ")"
print("  Greedy by weight : X = " + teks_x + ", bobot = " + format(bobot, "g") + ", profit = " + str(profit))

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
x = [0, 0, 0]
sisa = K
bobot = 0
profit = 0
for i in urutan:
    if sisa <= 0:
        break
    if objek[i][0] <= sisa:
        x[i] = 1
        sisa = sisa - objek[i][0]
        bobot = bobot + objek[i][0]
        profit = profit + objek[i][1]
    else:
        fraksi = sisa / objek[i][0]
        x[i] = fraksi
        bobot = bobot + sisa
        profit = profit + fraksi * objek[i][1]
        sisa = 0
teks_x = "("
for i in range(n):
    if i > 0:
        teks_x = teks_x + ", "
    nilai = x[i]
    pecahan = Fraction(nilai).limit_denominator(100)
    if pecahan.denominator == 1:
        teks_x = teks_x + str(pecahan.numerator)
    else:
        teks_x = teks_x + str(pecahan.numerator) + "/" + str(pecahan.denominator)
teks_x = teks_x + ")"
print("  Greedy by profit : X = " + teks_x + ", bobot = " + format(bobot, "g") + ", profit = " + str(profit))

print()
print("  -> By density: ambil objek 2 utuh (15), lalu fraksi 1/2 objek 3 (5/10); profit 24 + 7,5 = 31,5.")
print("  -> By weight: objek 3 utuh (10), lalu fraksi 2/3 objek 2; profit 15 + 16 = 31,0.")
print("  -> By profit: objek 1 utuh (18), lalu fraksi 2/15 objek 2; profit 25 + 3,2 = 28,2.")
