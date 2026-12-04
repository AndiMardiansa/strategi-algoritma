# Evaluasi Polinom (Brute Force vs Perbaikan)
# p(x) = 2x^2 + 3x + 4, dengan a = [a0, a1, a2] = [4, 3, 2].
# Cara brute force: tiap suku a[i]*t**i menghitung t**i dari nol,
# total perkalian O(n^2).
# Cara perbaikan: pangkat t dihitung bertahap, tiap suku hanya
# butuh satu perkalian tambahan. Kompleksitas O(n).

a = [4, 3, 2]
t = 2
print("a =", a, "(p(x) = 2x^2 + 3x + 4), t =", t)

# Brute force
p = 0
for i in range(len(a)):
    pangkat_t = 1
    for j in range(i):
        pangkat_t = pangkat_t * t
    p = p + a[i] * pangkat_t
print("polinom  (brute force) =", p)

# Perbaikan
p2 = 0
pangkat_t = 1  # t**0
for i in range(len(a)):
    p2 = p2 + a[i] * pangkat_t
    pangkat_t = pangkat_t * t
print("polinom2 (perbaikan)   =", p2)
