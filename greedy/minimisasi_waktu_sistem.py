# Minimisasi Waktu di dalam Sistem (Greedy)
# T = jumlah waktu pelanggan di dalam sistem = (S1) + (S1+S2) + ...
# Strategi greedy: layani pelanggan dengan waktu pelayanan
# terkecil dulu (Shortest Processing Time). Strategi ini OPTIMAL
# (terbukti dengan exhaustive search di bawah).
# Kompleksitas: O(n log n) karena pengurutan.

from itertools import permutations

print("=== Minimisasi Waktu di dalam Sistem — Greedy ===\n")

# t[i] = waktu pelayanan pelanggan ke-(i+1)
t = [5, 10, 3]

teks_waktu = ""
for i in range(len(t)):
    if i > 0:
        teks_waktu = teks_waktu + ", "
    teks_waktu = teks_waktu + "pelanggan " + str(i + 1) + " = " + str(t[i])
print("Waktu pelayanan: " + teks_waktu)

# Strategi greedy: urutkan pelanggan dari waktu pelayanan terkecil
pasangan = []
for i in range(len(t)):
    pasangan.append([t[i], i + 1])
pasangan.sort()
urutan_greedy = []
for waktu, nomor in pasangan:
    urutan_greedy.append(nomor)

# Hitung T untuk urutan greedy
kumulatif = 0
rincian = []
total = 0
for nomor in urutan_greedy:
    kumulatif = kumulatif + t[nomor - 1]
    rincian.append(str(kumulatif))
    total = total + kumulatif

print("\nStrategi greedy (waktu pelayanan terkecil dulu):")
print("  Urutan pelayanan : " + str(urutan_greedy))
print("  T = " + " + ".join(rincian) + " = " + str(total))
print("  -> T = " + str(total) + " (optimal)")

# Bukti dengan exhaustive search: coba semua permutasi
hasil_permutasi = []
for perm in permutations(range(len(t))):
    kumulatif = 0
    nilai_t = 0
    for idx in perm:
        kumulatif = kumulatif + t[idx]
        nilai_t = nilai_t + kumulatif
    urutan = []
    for idx in perm:
        urutan.append(idx + 1)
    hasil_permutasi.append([nilai_t, urutan])
hasil_permutasi.sort()

print("\nSemua permutasi beserta nilai T-nya:")
for nilai, urutan in hasil_permutasi:
    tanda = ""
    if nilai == total:
        tanda = "  <-- minimum (greedy)"
    print("  Urutan " + str(urutan) + ": T = " + str(nilai) + tanda)

print()
print("Nilai T minimum dari semua permutasi = " + str(hasil_permutasi[0][0]))
print("Terbukti: greedy (urut menaik) menghasilkan T minimum.")
