# Cryptarithmetic SEND + MORE = MONEY (Brute Force)
# Ide: coba semua permutasi digit untuk huruf-huruf yang ada,
# lalu periksa apakah SEND + MORE = MONEY.
# M = 1 sudah pasti karena jumlah dua bilangan 4-digit menghasilkan
# bilangan 5-digit. Sisa 7 huruf (S, E, N, D, O, R, Y) dicoba
# dengan semua permutasi dari digit tersisa (9P7 = 181440).
# Kompleksitas: O(P(n, k)) dengan k jumlah huruf.

from itertools import permutations

huruf = "SENDMORY"

# Digit yang masih bisa dipakai (M sudah pasti 1)
digit_tersisa = []
for d in range(10):
    if d != 1:
        digit_tersisa.append(d)

peta = {}
send = 0
more = 0
money = 0
ketemu = False

for perm in permutations(digit_tersisa, 7):
    peta["S"] = perm[0]
    peta["E"] = perm[1]
    peta["N"] = perm[2]
    peta["D"] = perm[3]
    peta["O"] = perm[4]
    peta["R"] = perm[5]
    peta["Y"] = perm[6]
    peta["M"] = 1

    # Huruf pertama tidak boleh 0
    if peta["S"] == 0:
        continue

    send = 1000 * peta["S"] + 100 * peta["E"] + 10 * peta["N"] + peta["D"]
    more = 1000 * peta["M"] + 100 * peta["O"] + 10 * peta["R"] + peta["E"]
    money = 10000 * peta["M"] + 1000 * peta["O"] + 100 * peta["N"] + 10 * peta["E"] + peta["Y"]

    if send + more == money:
        ketemu = True
        break

print("Pemetaan huruf -> digit:")
for h in huruf:
    print("  " + h + " = " + str(peta[h]))

print()
print("Verifikasi: " + str(send) + " + " + str(more) + " = " + str(money))
