# Min-Maks (Brute Force vs Divide and Conquer)
# Brute force (MinMaks1): bandingkan tiap elemen dengan min dan maks
# sejauh ini, butuh 2 perbandingan per elemen: total 2n-2.
# Divide & Conquer (MinMaks2): bagi larik jadi dua bagian sampai
# tiap bagian tinggal 1 atau 2 elemen, cari min-maks tiap bagian,
# lalu gabungkan. Total perbandingan 3n/2 - 2, lebih sedikit.
# Di bawah ini pembagian dan penggabungan dilakukan dengan tumpukan
# (tanpa rekursi): segmen yang belum selesai menunggu di tumpukan,
# hasilnya disimpan di tabel hasil_segmen.

contoh = [
    ["Contoh 1", [4, 12, 23, 9, 21, 1, 35, 2], True, True],
    ["Contoh 2", [4, 12, 23, 9, 21, 1, 35, 2, 24], True, False],
    ["Larik 1 elemen", [7], False, False],
    ["Larik 2 elemen", [5, 9], False, False],
]

pertama = True
for label, a, pakai_nama_panjang, pakai_rumus in contoh:
    if not pertama:
        print()
    pertama = False
    n = len(a)
    print(label + ": " + str(a))

    # Brute force
    minimum = a[0]
    maksimum = a[0]
    banding = 0
    for i in range(1, n):
        if a[i] < minimum:
            minimum = a[i]
        banding = banding + 1
        if a[i] > maksimum:
            maksimum = a[i]
        banding = banding + 1
    if pakai_nama_panjang:
        if pakai_rumus:
            print("  Brute force (MinMaks1) : min = " + str(minimum) + ", maks = " + str(maksimum) + ", perbandingan = " + str(banding) + " (2n-2 = " + str(2 * n - 2) + ")")
        else:
            print("  Brute force (MinMaks1) : min = " + str(minimum) + ", maks = " + str(maksimum) + ", perbandingan = " + str(banding))
    else:
        print("  Brute force : min = " + str(minimum) + ", maks = " + str(maksimum) + ", perbandingan = " + str(banding))

    # Divide & Conquer dengan tumpukan segmen.
    # Tiap segmen [i, j]: kalau 1 elemen, min = maks = elemen itu;
    # kalau 2 elemen, cukup 1 perbandingan; kalau lebih besar, bagi
    # dua dan gabungkan hasil kedua bagiannya (2 perbandingan).
    tumpukan = [[0, n - 1]]
    hasil_segmen = {}
    while tumpukan:
        i = tumpukan[-1][0]
        j = tumpukan[-1][1]
        if i == j:
            hasil_segmen[(i, j)] = [a[i], a[i], 0]
            tumpukan.pop()
        elif i == j - 1:
            if a[i] < a[j]:
                hasil_segmen[(i, j)] = [a[i], a[j], 1]
            else:
                hasil_segmen[(i, j)] = [a[j], a[i], 1]
            tumpukan.pop()
        else:
            k = (i + j) // 2
            if (i, k) in hasil_segmen and (k + 1, j) in hasil_segmen:
                min_kiri = hasil_segmen[(i, k)][0]
                maks_kiri = hasil_segmen[(i, k)][1]
                banding_kiri = hasil_segmen[(i, k)][2]
                min_kanan = hasil_segmen[(k + 1, j)][0]
                maks_kanan = hasil_segmen[(k + 1, j)][1]
                banding_kanan = hasil_segmen[(k + 1, j)][2]
                if min_kiri < min_kanan:
                    minimum_dc = min_kiri
                else:
                    minimum_dc = min_kanan
                if maks_kiri > maks_kanan:
                    maksimum_dc = maks_kiri
                else:
                    maksimum_dc = maks_kanan
                hasil_segmen[(i, j)] = [minimum_dc, maksimum_dc, banding_kiri + banding_kanan + 2]
                tumpukan.pop()
            else:
                tumpukan.append([i, k])
                tumpukan.append([k + 1, j])
    minimum_dc = hasil_segmen[(0, n - 1)][0]
    maksimum_dc = hasil_segmen[(0, n - 1)][1]
    banding_dc = hasil_segmen[(0, n - 1)][2]
    if pakai_nama_panjang:
        if pakai_rumus:
            print("  Divide & Conquer (MinMaks2): min = " + str(minimum_dc) + ", maks = " + str(maksimum_dc) + ", perbandingan = " + str(banding_dc) + " (3n/2-2 = " + str(int(3 * n / 2) - 2) + ")")
        else:
            print("  Divide & Conquer (MinMaks2): min = " + str(minimum_dc) + ", maks = " + str(maksimum_dc) + ", perbandingan = " + str(banding_dc))
    else:
        print("  Divide & Conquer : min = " + str(minimum_dc) + ", maks = " + str(maksimum_dc) + ", perbandingan = " + str(banding_dc))
