# Algoritma Prim (MST) — Greedy
# Ide: mulai dari sisi berbobot minimum, lalu berulang kali tambah
# sisi termurah yang menghubungkan simpul di dalam pohon dengan
# simpul di luar pohon, sampai semua simpul tercakup.
# Kompleksitas: O(V * E) dengan implementasi sederhana ini.

print("=== Algoritma Prim (MST) — Greedy ===\n")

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

print("Sisi graf (u, v, bobot):")
for s in sisi:
    print("  " + str(s))

# Kumpulkan semua simpul
simpul = []
for u, v, w in sisi:
    if u not in simpul:
        simpul.append(u)
    if v not in simpul:
        simpul.append(v)

print("\nLangkah Prim (mulai dari sisi berbobot minimum):")

# Mulai dari sisi berbobot minimum
u0 = sisi[0][0]
v0 = sisi[0][1]
w0 = sisi[0][2]
mst = [(u0, v0)]
total = w0
dalam_t = [u0, v0]
print("  Langkah 1: tambah sisi (" + str(u0) + ", " + str(v0) + ") bobot " + str(w0))

langkah = 1
while len(mst) < len(simpul) - 1:
    # Cari sisi termurah yang menghubungkan pohon dengan simpul luar
    sisi_terbaik = None
    bobot_terbaik = 999999
    for u, v, w in sisi:
        u_di_dalam = u in dalam_t
        v_di_dalam = v in dalam_t
        if u_di_dalam != v_di_dalam:
            if w < bobot_terbaik:
                bobot_terbaik = w
                sisi_terbaik = (u, v, w)
    u = sisi_terbaik[0]
    v = sisi_terbaik[1]
    w = sisi_terbaik[2]
    mst.append((u, v))
    total = total + w
    if u not in dalam_t:
        dalam_t.append(u)
    if v not in dalam_t:
        dalam_t.append(v)
    langkah = langkah + 1
    print("  Langkah " + str(langkah) + ": tambah sisi (" + str(u) + ", " + str(v) + ") bobot " + str(w))

print()
print("Sisi MST      : " + str(mst))
print("Total bobot   : " + str(total))
print("  -> MST berbobot total 105 (sesuai slide).")
