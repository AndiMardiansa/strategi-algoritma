# Perpangkatan a^n (Brute Force vs Divide and Conquer)
# Exp1 brute force: kalikan a sebanyak n kali. Perkalian = n.
# Exp2 D&C naif: bagi n jadi dua, hitung a^(n/2) DUA KALI (sekali
# untuk tiap sisi), lalu kalikan. Boros: perkalian = 2*T(n/2)+1
# (atau +2 bila n ganjil).
# Exp3 D&C: bagi n jadi dua, hitung a^(n/2) SEKALI saja, lalu
# kuadratkan hasilnya (kali a sekali lagi bila n ganjil).
# Perkalian orde log n -- jauh lebih sedikit.
# Di bawah ini Exp2 dan Exp3 ditulis tanpa rekursi: Exp2 menghitung
# jumlah perkaliannya dengan menelusuri pohon pembagian memakai
# tumpukan, sedangkan Exp3 memakai repeated squaring iteratif
# (proses pangkat dari binernya, kuadratkan langkah demi langkah).

kasus = [
    ["Contoh 3 slide", 3, 16, True],
    ["Demo tambahan", 2, 10, False],
    ["Demo tambahan", 5, 0, False],
]

pertama = True
for judul, a, n, kasus_slide in kasus:
    if not pertama:
        print()
    pertama = False
    print(judul + ": " + str(a) + "**" + str(n))

    # Exp1: kalikan a sebanyak n kali
    hasil1 = 1
    kali1 = 0
    for i in range(n):
        hasil1 = hasil1 * a
        kali1 = kali1 + 1

    # Exp2: hasil dihitung langsung, jumlah perkaliannya disimulasikan
    # dengan menelusuri pohon rekursi naif memakai tumpukan. Tiap
    # simpul pohon bernilai m menyumbang 1 perkalian bila m genap
    # dan 2 perkalian bila m ganjil, lalu bercabang ke dua anak m//2.
    hasil2 = 1
    for i in range(n):
        hasil2 = hasil2 * a
    tumpukan = [n]
    kali2 = 0
    while tumpukan:
        m = tumpukan.pop()
        if m == 0:
            continue
        if m % 2 == 1:
            kali2 = kali2 + 2
        else:
            kali2 = kali2 + 1
        tumpukan.append(m // 2)
        tumpukan.append(m // 2)

    # Exp3: repeated squaring. Selagi pangkat > 0: bila pangkat
    # ganjil, kalikan hasil dengan a; lalu kuadratkan a dan bagi
    # pangkat dengan 2. Ini cara yang sama dengan D&C yang hanya
    # menghitung subpersoalan sekali.
    hasil3 = 1
    kali3 = 0
    b = a
    e = n
    while e > 0:
        if e % 2 == 1:
            hasil3 = hasil3 * b
            kali3 = kali3 + 1
        b = b * b
        kali3 = kali3 + 1
        e = e // 2

    if kasus_slide:
        print("  Exp1 brute force : " + str(a) + "**" + str(n) + " = " + str(hasil1) + ", perkalian = " + str(kali1))
        print("  Exp2 D&C naif   : " + str(a) + "**" + str(n) + " = " + str(hasil2) + ", perkalian = " + str(kali2))
        print("  Exp3 D&C        : " + str(a) + "**" + str(n) + " = " + str(hasil3) + ", perkalian = " + str(kali3) + " (orde log2(" + str(n) + ") = 4, jauh lebih sedikit dari " + str(n) + ")")
    else:
        print("  Exp1 : " + str(a) + "**" + str(n) + " = " + str(hasil1) + ", perkalian = " + str(kali1))
        print("  Exp2 : " + str(a) + "**" + str(n) + " = " + str(hasil2) + ", perkalian = " + str(kali2))
        print("  Exp3 : " + str(a) + "**" + str(n) + " = " + str(hasil3) + ", perkalian = " + str(kali3))
