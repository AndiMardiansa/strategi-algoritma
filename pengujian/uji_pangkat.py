# Uji Pangkat: Brute Force vs Divide and Conquer
# Pangkat diuji kelipatan sepuluh: n = 10, 100, 1000, 10000,
# 100000, 1000000 (pangkat 10), dengan basis a = 2.
# Diukur waktu jalan dan jumlah perkalian, lalu dibuat grafik
# perbandingannya.
# Brute force (Exp1): kalikan a sebanyak n kali. Perkalian = n.
# D&C naif (Exp2): hitung a^(n/2) dua kali, lalu kalikan.
# Perkalian = 2*T(n/2)+1, lebih boros dari brute force. Di sini
# hanya dihitung jumlah perkaliannya (lihat perpangkatan.py).
# D&C (Exp3): hitung a^(n/2) sekali saja, lalu kuadratkan.
# Perkalian orde log n, jauh lebih sedikit.
# Supaya yang diukur kecepatan algoritmanya (bukan besar
# angkanya), waktu diukur dengan modulus 1000000007: hasil
# perkaliannya dibatasi, jadi angka tidak membesar sampai
# ratusan ribu digit. Jumlah perkaliannya tetap sama.
# Waktu diukur 3 kali dan diambil yang tercepat.

import os
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = os.path.dirname(os.path.abspath(__file__))

a = 2
mod = 1000000007
pangkat = [10, 100, 1000, 10000, 100000, 1000000]

hasil_n = []
hasil_waktu_bf = []
hasil_waktu_dc = []
hasil_kali_bf = []
hasil_kali_dc = []
hasil_kali_exp2 = []

for n in pangkat:
    # Exp1 brute force
    waktu_bf = None
    kali_bf = 0
    hasil_bf = 0
    for ulang in range(3):
        mulai = time.perf_counter()
        hasil = 1
        kali = 0
        for i in range(n):
            hasil = hasil * a % mod
            kali = kali + 1
        selesai = time.perf_counter()
        if waktu_bf is None or selesai - mulai < waktu_bf:
            waktu_bf = selesai - mulai
            kali_bf = kali
            hasil_bf = hasil

    # Exp3 D&C (repeated squaring)
    waktu_dc = None
    kali_dc = 0
    hasil_dc = 0
    for ulang in range(3):
        mulai = time.perf_counter()
        hasil = 1
        kali = 0
        b = a
        e = n
        while e > 0:
            if e % 2 == 1:
                hasil = hasil * b % mod
                kali = kali + 1
            b = b * b % mod
            kali = kali + 1
            e = e // 2
        selesai = time.perf_counter()
        if waktu_dc is None or selesai - mulai < waktu_dc:
            waktu_dc = selesai - mulai
            kali_dc = kali
            hasil_dc = hasil

    # Exp2 D&C naif: jumlah perkaliannya disimulasikan dengan
    # menelusuri pohon pembagian memakai tumpukan (seperti di
    # perpangkatan.py). Tiap simpul bernilai m menyumbang 1
    # perkalian bila m genap dan 2 bila m ganjil.
    tumpukan = [n]
    kali_exp2 = 0
    while tumpukan:
        m = tumpukan.pop()
        if m == 0:
            continue
        if m % 2 == 1:
            kali_exp2 = kali_exp2 + 2
        else:
            kali_exp2 = kali_exp2 + 1
        tumpukan.append(m // 2)
        tumpukan.append(m // 2)

    print("n =", n, "| BF:", round(waktu_bf, 6), "detik,", kali_bf,
          "kali | D&C:", round(waktu_dc, 6), "detik,", kali_dc,
          "kali | Exp2 naif:", kali_exp2, "kali",
          "| hasil sama:", hasil_bf == hasil_dc == pow(a, n, mod))
    hasil_n.append(n)
    hasil_waktu_bf.append(waktu_bf)
    hasil_waktu_dc.append(waktu_dc)
    hasil_kali_bf.append(kali_bf)
    hasil_kali_dc.append(kali_dc)
    hasil_kali_exp2.append(kali_exp2)

# Simpan hasil ke CSV
nama_csv = os.path.join(folder, "hasil_pangkat.csv")
with open(nama_csv, "w") as f:
    f.write("n,waktu_bf_detik,waktu_dc_detik,kali_bf,kali_dc,kali_exp2\n")
    for i in range(len(hasil_n)):
        f.write(str(hasil_n[i]) + "," + str(hasil_waktu_bf[i]) + "," +
                str(hasil_waktu_dc[i]) + "," + str(hasil_kali_bf[i]) +
                "," + str(hasil_kali_dc[i]) + "," +
                str(hasil_kali_exp2[i]) + "\n")
print("CSV tersimpan:", nama_csv)

# Grafik perbandingan: waktu dan jumlah perkalian
plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)
plt.plot(hasil_n, hasil_waktu_bf, marker="o", label="Brute Force (Exp1)")
plt.plot(hasil_n, hasil_waktu_dc, marker="s", label="Divide and Conquer (Exp3)")
plt.xscale("log")
plt.xlabel("Pangkat (n)")
plt.ylabel("Waktu (detik)")
plt.title("Pangkat 2^n: Waktu Brute Force vs Divide and Conquer")
plt.legend()
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(hasil_n, hasil_kali_bf, marker="o", label="Brute Force (n kali)")
plt.plot(hasil_n, hasil_kali_exp2, marker="^", label="D&C naif (Exp2)")
plt.plot(hasil_n, hasil_kali_dc, marker="s", label="Divide and Conquer (orde log n)")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Pangkat (n)")
plt.ylabel("Jumlah perkalian")
plt.title("Pangkat 2^n: Jumlah Perkalian Brute Force vs Divide and Conquer")
plt.legend()
plt.grid(True)

plt.tight_layout()
nama_grafik = os.path.join(folder, "grafik_pangkat.png")
plt.savefig(nama_grafik)
print("Grafik tersimpan:", nama_grafik)
