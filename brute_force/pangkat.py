# Pangkat (Brute Force)
# Ide: kalikan a sebanyak n kali secara berurutan.
# Kompleksitas waktu O(n).

# 2**10
hasil = 1
for i in range(10):
    hasil = hasil * 2
print("2**10 =", hasil)

# 3**4
hasil = 1
for i in range(4):
    hasil = hasil * 3
print("3**4  =", hasil)

# 5**0
hasil = 1
for i in range(0):
    hasil = hasil * 5
print("5**0  =", hasil)
