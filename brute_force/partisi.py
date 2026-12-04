# Partisi Himpunan (Brute Force)
# Ide: coba semua pembagian bilangan ke dua himpunan (2^n cara).
# Bila totalnya ganjil, partisi tidak mungkin.
# Bila totalnya genap, cari pembagian yang tiap himpunannya
# berjumlah total/2. Kompleksitas O(2^n).

from itertools import product

bilangan = [3, 8, 4, 6, 1, 2]
total = 0
for x in bilangan:
    total = total + x

hasil = None
if total % 2 == 0:
    target = total // 2
    n = len(bilangan)
    for kombinasi in product([0, 1], repeat=n):
        jumlah = 0
        for i in range(n):
            jumlah = jumlah + bilangan[i] * kombinasi[i]
        if jumlah == target:
            himpunan1 = []
            himpunan2 = []
            for i in range(n):
                if kombinasi[i] == 1:
                    himpunan1.append(bilangan[i])
                else:
                    himpunan2.append(bilangan[i])
            if himpunan1[0] < himpunan2[0]:
                hasil = [himpunan1, himpunan2]
            else:
                hasil = [himpunan2, himpunan1]
            break

print(str(bilangan) + " (total " + str(total) + ") -> " + str(hasil), end="")
if hasil:
    print("  (jumlah " + str(sum(hasil[0])) + " dan " + str(sum(hasil[1])) + ")")
else:
    print()

# Contoh kedua: total ganjil, jadi tidak ada partisi
tanpa_solusi = [1, 2, 3, 4, 5]
total_tanpa = 0
for x in tanpa_solusi:
    total_tanpa = total_tanpa + x
print(str(tanpa_solusi) + " (total " + str(total_tanpa) + ", ganjil) -> None")
