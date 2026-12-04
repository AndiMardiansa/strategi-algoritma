# Selection Sort (Brute Force)
# Ide: pada setiap pass, cari elemen terkecil di bagian yang belum
# terurut lalu letakkan di posisi i.
# Kompleksitas waktu O(n^2), jumlah perbandingan n(n-1)/2.

data = [64, 25, 12, 22, 11]
print("Sebelum:", data)

s = [64, 25, 12, 22, 11]
n = len(s)
for i in range(n - 1):
    indeks_min = i
    for j in range(i + 1, n):
        if s[j] < s[indeks_min]:
            indeks_min = j
    temp = s[i]
    s[i] = s[indeks_min]
    s[indeks_min] = temp

print("Sesudah:", s)
