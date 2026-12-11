# Uji Min-Maks: Brute Force vs Divide and Conquer
# Data diuji kelipatan sepuluh: n = 10, 100, 1000, 10000,
# 100000, 1000000 (pangkat 10). Diukur waktu jalan dan jumlah
# perbandingan, lalu dibuat grafik perbandingannya.
# Brute force (MinMaks1): 2 perbandingan per elemen, total 2n-2.
# Divide and Conquer (MinMaks2): adu pasangan dulu, lalu cari
# min dari yang kecil dan maks dari yang besar. Total
# perbandingan 3n/2 - 2. Versi ini sama hasilnya dengan MinMaks2
# rekursif di divide_and_conquer/min_maks.py, tapi ditulis
# iteratif supaya tidak butuh tumpukan dan tabel hasil segmen.
# Waktu diukur 3 kali dan diambil yang tercepat.

import os
import random
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = os.path.dirname(os.path.abspath(__file__))
random.seed(0)

ukuran = [10, 100, 1000, 10000, 100000, 1000000]

hasil_n = []
hasil_waktu_bf = []
hasil_waktu_dc = []
hasil_banding_bf = []
hasil_banding_dc = []

for n in ukuran:
    a = []
    for i in range(n):
        a.append(random.randint(0, 1000000))

    # Brute force: bandingkan tiap elemen dengan min dan maks
    waktu_bf = None
    banding_bf = 0
    minimum_bf = 0
    maksimum_bf = 0
    for ulang in range(3):
        mulai = time.perf_counter()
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
        selesai = time.perf_counter()
        if waktu_bf is None or selesai - mulai < waktu_bf:
            waktu_bf = selesai - mulai
            banding_bf = banding
            minimum_bf = minimum
            maksimum_bf = maksimum

    # Divide and Conquer: adu pasangan, lalu turnamen
    waktu_dc = None
    banding_dc = 0
    minimum_dc = 0
    maksimum_dc = 0
    for ulang in range(3):
        mulai = time.perf_counter()
        kecil = []
        besar = []
        banding = 0
        for i in range(0, n - 1, 2):
            if a[i] < a[i + 1]:
                kecil.append(a[i])
                besar.append(a[i + 1])
            else:
                kecil.append(a[i + 1])
                besar.append(a[i])
            banding = banding + 1
        if n % 2 == 1:
            kecil.append(a[n - 1])
            besar.append(a[n - 1])
        minimum = kecil[0]
        for i in range(1, len(kecil)):
            if kecil[i] < minimum:
                minimum = kecil[i]
            banding = banding + 1
        maksimum = besar[0]
        for i in range(1, len(besar)):
            if besar[i] > maksimum:
                maksimum = besar[i]
            banding = banding + 1
        selesai = time.perf_counter()
        if waktu_dc is None or selesai - mulai < waktu_dc:
            waktu_dc = selesai - mulai
            banding_dc = banding
            minimum_dc = minimum
            maksimum_dc = maksimum

    print("n =", n, "-> min =", minimum_bf, "maks =", maksimum_bf,
          "| BF:", round(waktu_bf, 4), "detik,", banding_bf, "banding",
          "| D&C:", round(waktu_dc, 4), "detik,", banding_dc, "banding",
          "| hasil sama:", minimum_bf == minimum_dc and maksimum_bf == maksimum_dc)
    hasil_n.append(n)
    hasil_waktu_bf.append(waktu_bf)
    hasil_waktu_dc.append(waktu_dc)
    hasil_banding_bf.append(banding_bf)
    hasil_banding_dc.append(banding_dc)

# Simpan hasil ke CSV
nama_csv = os.path.join(folder, "hasil_minmaks.csv")
with open(nama_csv, "w") as f:
    f.write("n,waktu_bf_detik,waktu_dc_detik,banding_bf,banding_dc\n")
    for i in range(len(hasil_n)):
        f.write(str(hasil_n[i]) + "," + str(hasil_waktu_bf[i]) + "," +
                str(hasil_waktu_dc[i]) + "," + str(hasil_banding_bf[i]) +
                "," + str(hasil_banding_dc[i]) + "\n")
print("CSV tersimpan:", nama_csv)

# Grafik perbandingan: waktu dan jumlah perbandingan
plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)
plt.plot(hasil_n, hasil_waktu_bf, marker="o", label="Brute Force")
plt.plot(hasil_n, hasil_waktu_dc, marker="s", label="Divide and Conquer")
plt.xscale("log")
plt.xlabel("Jumlah data (n)")
plt.ylabel("Waktu (detik)")
plt.title("Min-Maks: Waktu Brute Force vs Divide and Conquer")
plt.legend()
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(hasil_n, hasil_banding_bf, marker="o", label="Brute Force (2n-2)")
plt.plot(hasil_n, hasil_banding_dc, marker="s", label="Divide and Conquer (3n/2-2)")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Jumlah data (n)")
plt.ylabel("Jumlah perbandingan")
plt.title("Min-Maks: Jumlah Perbandingan Brute Force vs Divide and Conquer")
plt.legend()
plt.grid(True)

plt.tight_layout()
nama_grafik = os.path.join(folder, "grafik_minmaks.png")
plt.savefig(nama_grafik)
print("Grafik tersimpan:", nama_grafik)
