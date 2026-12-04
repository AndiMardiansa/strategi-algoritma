# Faktorial (Brute Force / Iteratif)
# Definisi: n! = 1 x 2 x ... x n, dengan 0! = 1.
# Kompleksitas waktu O(n).

# 5!
hasil = 1
for i in range(1, 6):
    hasil = hasil * i
print("5! =", hasil)

# 0!
hasil = 1
for i in range(1, 1):
    hasil = hasil * i
print("0! =", hasil)
