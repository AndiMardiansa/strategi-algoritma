# Cari Elemen Terbesar (Brute Force)
# Ide: bandingkan elemen terbesar sejauh ini dengan tiap elemen
# berikutnya satu per satu. Kompleksitas waktu O(n).

data = [4, 12, 23, 9, 21, 1, 35, 2, 24, 11]

maks = data[0]
for i in range(1, len(data)):
    if data[i] > maks:
        maks = data[i]

print("Data:", data)
print("Elemen terbesar:", maks)
