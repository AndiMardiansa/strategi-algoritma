# Penukaran Uang / Coin Exchange (Greedy)
# Ide greedy: selalu ambil koin terbesar yang masih muat di sisa
# jumlah, ulangi sampai sisa 0. Strategi ini optimal bila sistem
# koinnya kanonik (misal Rupiah atau koin US), tetapi TIDAK selalu
# optimal untuk sistem koin sembarang.
# Kompleksitas greedy: O(n log n) karena pengurutan.
# Optimal (pembanding) dihitung dengan Dynamic Programming O(n*m).

print("=== Penukaran Uang (Coin Exchange) — Greedy ===\n")

print("Contoh slide:")
jumlah = 32
koin = [1, 5, 10, 25]
koin_terurut = sorted(koin, reverse=True)
sisa = jumlah
hasil_greedy = []
for k in koin_terurut:
    while sisa >= k:
        hasil_greedy.append(k)
        sisa = sisa - k
# Optimal dengan Dynamic Programming
tak_hingga = 999999
dp = []
pilihan = []
for a in range(jumlah + 1):
    dp.append(tak_hingga)
    pilihan.append(-1)
dp[0] = 0
for a in range(1, jumlah + 1):
    for k in koin:
        if k <= a and dp[a - k] + 1 < dp[a]:
            dp[a] = dp[a - k] + 1
            pilihan[a] = k
hasil_optimal = []
a = jumlah
while a > 0:
    k = pilihan[a]
    hasil_optimal.append(k)
    a = a - k
hasil_optimal = sorted(hasil_optimal, reverse=True)
print("  Jumlah         : " + str(jumlah) + ", koin tersedia : " + str(koin))
print("  Greedy         : " + str(hasil_greedy) + " (" + str(len(hasil_greedy)) + " koin)")
print("  Optimal (DP)   : " + str(hasil_optimal) + " (" + str(len(hasil_optimal)) + " koin)")
print("  -> Greedy OPTIMAL.\n")

print("Contoh tandingan (greedy tidak optimal):")
print("  a)")
jumlah = 7
koin = [5, 4, 3, 1]
koin_terurut = sorted(koin, reverse=True)
sisa = jumlah
hasil_greedy = []
for k in koin_terurut:
    while sisa >= k:
        hasil_greedy.append(k)
        sisa = sisa - k
tak_hingga = 999999
dp = []
pilihan = []
for a in range(jumlah + 1):
    dp.append(tak_hingga)
    pilihan.append(-1)
dp[0] = 0
for a in range(1, jumlah + 1):
    for k in koin:
        if k <= a and dp[a - k] + 1 < dp[a]:
            dp[a] = dp[a - k] + 1
            pilihan[a] = k
hasil_optimal = []
a = jumlah
while a > 0:
    k = pilihan[a]
    hasil_optimal.append(k)
    a = a - k
hasil_optimal = sorted(hasil_optimal, reverse=True)
print("  Jumlah         : " + str(jumlah) + ", koin tersedia : " + str(koin))
print("  Greedy         : " + str(hasil_greedy) + " (" + str(len(hasil_greedy)) + " koin)")
print("  Optimal (DP)   : " + str(hasil_optimal) + " (" + str(len(hasil_optimal)) + " koin)")
print("  -> Greedy TIDAK OPTIMAL (memakai lebih banyak koin).\n")

print("  b)")
jumlah = 15
koin = [10, 7, 1]
koin_terurut = sorted(koin, reverse=True)
sisa = jumlah
hasil_greedy = []
for k in koin_terurut:
    while sisa >= k:
        hasil_greedy.append(k)
        sisa = sisa - k
tak_hingga = 999999
dp = []
pilihan = []
for a in range(jumlah + 1):
    dp.append(tak_hingga)
    pilihan.append(-1)
dp[0] = 0
for a in range(1, jumlah + 1):
    for k in koin:
        if k <= a and dp[a - k] + 1 < dp[a]:
            dp[a] = dp[a - k] + 1
            pilihan[a] = k
hasil_optimal = []
a = jumlah
while a > 0:
    k = pilihan[a]
    hasil_optimal.append(k)
    a = a - k
hasil_optimal = sorted(hasil_optimal, reverse=True)
print("  Jumlah         : " + str(jumlah) + ", koin tersedia : " + str(koin))
print("  Greedy         : " + str(hasil_greedy) + " (" + str(len(hasil_greedy)) + " koin)")
print("  Optimal (DP)   : " + str(hasil_optimal) + " (" + str(len(hasil_optimal)) + " koin)")
print("  -> Greedy TIDAK OPTIMAL (memakai lebih banyak koin).\n")

print("  c)")
jumlah = 20
koin = [15, 10, 1]
koin_terurut = sorted(koin, reverse=True)
sisa = jumlah
hasil_greedy = []
for k in koin_terurut:
    while sisa >= k:
        hasil_greedy.append(k)
        sisa = sisa - k
tak_hingga = 999999
dp = []
pilihan = []
for a in range(jumlah + 1):
    dp.append(tak_hingga)
    pilihan.append(-1)
dp[0] = 0
for a in range(1, jumlah + 1):
    for k in koin:
        if k <= a and dp[a - k] + 1 < dp[a]:
            dp[a] = dp[a - k] + 1
            pilihan[a] = k
hasil_optimal = []
a = jumlah
while a > 0:
    k = pilihan[a]
    hasil_optimal.append(k)
    a = a - k
hasil_optimal = sorted(hasil_optimal, reverse=True)
print("  Jumlah         : " + str(jumlah) + ", koin tersedia : " + str(koin))
print("  Greedy         : " + str(hasil_greedy) + " (" + str(len(hasil_greedy)) + " koin)")
print("  Optimal (DP)   : " + str(hasil_optimal) + " (" + str(len(hasil_optimal)) + " koin)")
print("  -> Greedy TIDAK OPTIMAL (memakai lebih banyak koin).\n")

print("Contoh Rupiah: Rp178.400")
jumlah = 178400
pecahan = [100000, 50000, 20000, 5000, 2000, 1000, 500, 200, 100]
pecahan_terurut = sorted(pecahan, reverse=True)
sisa = jumlah
hasil_rupiah = []
for p in pecahan_terurut:
    while sisa >= p:
        hasil_rupiah.append(p)
        sisa = sisa - p
print("  Pecahan tersedia : " + str(pecahan))
print("  Greedy           : " + str(hasil_rupiah) + " (" + str(len(hasil_rupiah)) + " lembar/koin)")
print("  Total            : Rp" + format(sum(hasil_rupiah), ","))
print("  -> Untuk pecahan Rupiah, greedy optimal (sistem kanonik).")
