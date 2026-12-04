# Algoritma Kruskal (MST) — Greedy
# Ide: urutkan semua sisi berdasarkan bobot menaik, lalu ambil sisi
# satu per satu; sisi ditolak bila membentuk sirkuit (kedua ujungnya
# sudah terhubung di komponen yang sama). Berhenti setelah V-1 sisi.
# Kompleksitas: O(E log E) karena pengurutan.

print("=== Algoritma Kruskal (MST) — Greedy ===\n")

# Sisi graf sebagai (u, v, bobot), sudah terurut bobot menaik
sisi = [
    (1, 2, 10),
    (3, 6, 15),
    (4, 6, 20),
    (2, 6, 25),
    (1, 4, 30),
    (3, 5, 35),
    (2, 5, 40),
    (1, 5, 45),
    (2, 3, 50),
    (5, 6, 55),
]

print("Sisi graf diurutkan berdasarkan bobot menaik:")
for s in sisi:
    print("  " + str(s))

# Tiap simpul mula-mula membentuk komponennya sendiri (label = simpul itu)
label = {}
for u, v, w in sisi:
    label[u] = u
    label[v] = v

mst = []
for u, v, w in sisi:
    if label[u] != label[v]:
        # Terima: gabungkan komponen v ke komponen u
        mst.append((u, v, w))
        label_lama = label[v]
        label_baru = label[u]
        for simpul in label:
            if label[simpul] == label_lama:
                label[simpul] = label_baru

print("\nProses Kruskal:")
for u, v, w in sisi:
    if (u, v, w) in mst:
        print("  Sisi (" + str(u) + ", " + str(v) + ") bobot " + str(w) + ": DITERIMA (tidak membentuk sirkuit)")
    else:
        print("  Sisi (" + str(u) + ", " + str(v) + ") bobot " + str(w) + ": DITOLAK (membentuk sirkuit)")

sisi_mst = []
for u, v, w in mst:
    sisi_mst.append((u, v))
total = 0
for u, v, w in mst:
    total = total + w

print()
print("Sisi MST      : " + str(sisi_mst))
print("Urutan tambah : " + str(mst))
print("Total bobot   : " + str(total))
print("  -> MST sama dengan hasil Prim: total 105, sisi (1,2), (3,6), (4,6), (2,6), (3,5).")
