# Uji Bilangan Prima (Brute Force)
# Versi slide: bagi n dengan 2..n-1. Bila ada yang membagi habis,
# n bukan prima. Kompleksitas O(n).
# Versi perbaikan: cukup membagi sampai akar(n), karena bila n
# komposit, n = p*q dengan p <= akar(n). Kompleksitas O(akar n).

for n in [29, 30, 97, 1, 2]:
    # Versi slide
    prima_slide = True
    if n < 2:
        prima_slide = False
    else:
        for i in range(2, n):
            if n % i == 0:
                prima_slide = False
                break

    # Versi perbaikan
    prima = True
    if n < 2:
        prima = False
    else:
        i = 2
        while i * i <= n:
            if n % i == 0:
                prima = False
                break
            i = i + 1

    print(f"{n}: versi slide = {prima_slide}, versi perbaikan = {prima}")
