# Bubble Sort (Brute Force)
# Ide: bandingkan s[k] dan s[k+1], tukar jika s[k] > s[k+1].
# Lakukan sebanyak n-1 pass sehingga elemen terbesar
# "menggelembung" ke akhir. Kompleksitas waktu O(n^2).

data = [64, 25, 12, 22, 11]
print("Sebelum:", data)

s = [64, 25, 12, 22, 11]
n = len(s)
for i in range(n - 1):
    for k in range(n - 1 - i):
        if s[k] > s[k + 1]:
            temp = s[k]
            s[k] = s[k + 1]
            s[k + 1] = temp

print("Sesudah:", s)
