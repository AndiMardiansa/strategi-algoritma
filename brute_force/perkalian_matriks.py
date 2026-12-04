# Perkalian Matriks (Brute Force)
# Setiap elemen C[i][j] dihitung langsung dari definisinya, yaitu
# jumlah hasil kali baris ke-i dari A dengan kolom ke-j dari B.
# Kompleksitas waktu O(n^3) -- tiga loop bersarang.

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
n = 2

# Siapkan matriks hasil C yang masih berisi 0
C = []
for i in range(n):
    baris = []
    for j in range(n):
        baris.append(0)
    C.append(baris)

for i in range(n):
    for j in range(n):
        total = 0
        for k in range(n):
            total = total + A[i][k] * B[k][j]
        C[i][j] = total

print("A =", A)
print("B =", B)
print("C = A x B =", C)
