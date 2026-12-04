# Evaluasi Pohon Ekspresi (Divide and Conquer)
# Pohon ditulis sebagai list bersarang: [operator, anak kiri, anak kanan],
# daunnya bilangan. Contoh: (5+7)/(8-2)*(4^2) ditulis
# ["*", ["/", ["+", 5, 7], ["-", 8, 2]], ["^", 4, 2]].
# Evaluasi dilakukan tanpa rekursi: tumpukan menyimpan simpul yang
# belum diproses bersama penanda "sudah dikunjungi". Simpul daun
# langsung diletakkan di tumpukan nilai; bila simpul operator sudah
# dikunjungi (kedua anaknya sudah dievaluasi), ambil dua nilai
# teratas, terapkan operatornya, dan simpan hasilnya.
# Pembagian dengan 0 dan 0^0 tidak diizinkan.

daftar = [
    ["Contoh slide: (5+7)/(8-2)*(4^2)", ["*", ["/", ["+", 5, 7], ["-", 8, 2]], ["^", 4, 2]], 32],
    ["Demo kedua: (10-4)*(2+3)", ["*", ["-", 10, 4], ["+", 2, 3]], 30],
    ["Demo ketiga: daun tunggal 42", 42, 42],
]

pertama = True
for judul, pohon, harapan in daftar:
    if not pertama:
        print()
    pertama = False
    print(judul)
    tumpukan = [[pohon, False]]
    nilai = []
    while tumpukan:
        simpul, dikunjungi = tumpukan.pop()
        if isinstance(simpul, list):
            if dikunjungi:
                kanan = nilai.pop()
                kiri = nilai.pop()
                op = simpul[0]
                if op == "+":
                    nilai.append(kiri + kanan)
                elif op == "-":
                    nilai.append(kiri - kanan)
                elif op == "*":
                    nilai.append(kiri * kanan)
                elif op == "/":
                    if kanan == 0:
                        raise ValueError("Pembagian dengan penyebut 0 tidak diizinkan.")
                    nilai.append(kiri / kanan)
                elif op == "^":
                    if kiri == 0 and kanan == 0:
                        raise ValueError("0**0 tidak diizinkan.")
                    nilai.append(kiri ** kanan)
            else:
                tumpukan.append([simpul, True])
                tumpukan.append([simpul[2], False])
                tumpukan.append([simpul[1], False])
        else:
            nilai.append(simpul)
    hasil = nilai[0]
    print("  Hasil evaluasi = " + str(hasil) + "  (diharapkan " + str(harapan) + ")")

print()
print("Demo kasus tidak diizinkan:")

try:
    pohon = ["/", 1, 0]
    tumpukan = [[pohon, False]]
    nilai = []
    while tumpukan:
        simpul, dikunjungi = tumpukan.pop()
        if isinstance(simpul, list):
            if dikunjungi:
                kanan = nilai.pop()
                kiri = nilai.pop()
                op = simpul[0]
                if op == "+":
                    nilai.append(kiri + kanan)
                elif op == "-":
                    nilai.append(kiri - kanan)
                elif op == "*":
                    nilai.append(kiri * kanan)
                elif op == "/":
                    if kanan == 0:
                        raise ValueError("Pembagian dengan penyebut 0 tidak diizinkan.")
                    nilai.append(kiri / kanan)
                elif op == "^":
                    if kiri == 0 and kanan == 0:
                        raise ValueError("0**0 tidak diizinkan.")
                    nilai.append(kiri ** kanan)
            else:
                tumpukan.append([simpul, True])
                tumpukan.append([simpul[2], False])
                tumpukan.append([simpul[1], False])
        else:
            nilai.append(simpul)
    hasil = nilai[0]
    print("  1/0 -> " + str(hasil))
except ValueError as e:
    print("  1/0 -> ValueError: " + str(e))

try:
    pohon = ["^", 0, 0]
    tumpukan = [[pohon, False]]
    nilai = []
    while tumpukan:
        simpul, dikunjungi = tumpukan.pop()
        if isinstance(simpul, list):
            if dikunjungi:
                kanan = nilai.pop()
                kiri = nilai.pop()
                op = simpul[0]
                if op == "+":
                    nilai.append(kiri + kanan)
                elif op == "-":
                    nilai.append(kiri - kanan)
                elif op == "*":
                    nilai.append(kiri * kanan)
                elif op == "/":
                    if kanan == 0:
                        raise ValueError("Pembagian dengan penyebut 0 tidak diizinkan.")
                    nilai.append(kiri / kanan)
                elif op == "^":
                    if kiri == 0 and kanan == 0:
                        raise ValueError("0**0 tidak diizinkan.")
                    nilai.append(kiri ** kanan)
            else:
                tumpukan.append([simpul, True])
                tumpukan.append([simpul[2], False])
                tumpukan.append([simpul[1], False])
        else:
            nilai.append(simpul)
    hasil = nilai[0]
    print("  0^0 -> " + str(hasil))
except ValueError as e:
    print("  0^0 -> ValueError: " + str(e))
