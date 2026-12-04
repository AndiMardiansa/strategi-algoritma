"""Evaluasi Polinom (Brute Force vs Perbaikan)
=============================================
Materi: Strategi Algoritma (IF2211) - Brute Force

p(x) = a[n]x^n + ... + a[1]x + a[0], dengan a[0] konstanta.
List a diberikan dari suku terendah: a = [a0, a1, ..., an].

1) polinom(a, t) -- brute force:
   setiap suku a[i]*t**i menghitung t**i dari nol (perkalian
   berulang i kali). Total perkalian ~ 1 + 2 + ... + n = O(n^2).

2) polinom2(a, t) -- perbaikan:
   pangkat t dihitung bertahap: pangkat *= t di tiap iterasi,
   sehingga tiap suku hanya butuh satu perkalian tambahan.
   Kompleksitas waktu: O(n).

(Cara yang lebih baik lagi adalah aturan Horner, O(n) dengan
lebih sedikit operasi, tetapi bukan topik file ini.)
"""


def polinom(a, t):
    """Evaluasi p(t) secara brute force. O(n^2)."""
    p = 0
    for i in range(len(a)):
        # t**i dihitung dari nol di setiap suku (brute force)
        pangkat_t = 1
        for _ in range(i):
            pangkat_t *= t
        p += a[i] * pangkat_t
    return p


def polinom2(a, t):
    """Evaluasi p(t) dengan pangkat dihitung bertahap. O(n)."""
    p = 0
    pangkat_t = 1  # t**0
    for i in range(len(a)):
        p += a[i] * pangkat_t
        pangkat_t *= t
    return p


if __name__ == "__main__":
    # p(x) = 2x^2 + 3x + 4
    a = [4, 3, 2]
    t = 2
    print("a =", a, "(p(x) = 2x^2 + 3x + 4), t =", t)
    print("polinom  (brute force) =", polinom(a, t))
    print("polinom2 (perbaikan)   =", polinom2(a, t))
