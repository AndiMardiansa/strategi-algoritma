# Algoritma Dijkstra — Greedy
# Ide: dari simpul awal, berulang kali pilih simpul yang belum
# selesai dengan jarak terkecil, lalu "relaksasi" semua sisi
# keluar dari simpul itu (perbarui jarak tetangga bila lewat
# simpul ini lebih pendek). Berlaku untuk graf berbobot non-negatif.
# Kompleksitas: O(V^2) dengan implementasi sederhana ini.

print("=== Algoritma Dijkstra — Greedy ===\n")

# Sisi graf sebagai (u, v, bobot)
sisi = [
    ("a", "b", 4),
    ("a", "c", 2),
    ("b", "c", 1),
    ("b", "d", 5),
    ("c", "d", 8),
    ("c", "e", 10),
    ("d", "e", 2),
    ("d", "z", 6),
    ("e", "z", 3),
]

print("Sisi graf (u, v, bobot):")
for s in sisi:
    print("  " + str(s))

# Bangun daftar tetangga (graf tak berarah)
graf = {}
for u, v, w in sisi:
    if u not in graf:
        graf[u] = []
    graf[u].append((v, w))
    if v not in graf:
        graf[v] = []
    graf[v].append((u, w))

awal = "a"
simpul = ["a", "b", "c", "d", "e", "z"]

jarak = {}
pendahulu = {}
for s in simpul:
    jarak[s] = 999999
    pendahulu[s] = None
jarak[awal] = 0

belum = []
for s in simpul:
    belum.append(s)

while belum:
    # Pilih simpul yang belum selesai dengan jarak terkecil
    u = belum[0]
    for s in belum:
        if jarak[s] < jarak[u]:
            u = s
    belum.remove(u)
    # Relaksasi: perbarui jarak tetangga bila lewat u lebih pendek
    for v, w in graf[u]:
        if jarak[u] + w < jarak[v]:
            jarak[v] = jarak[u] + w
            pendahulu[v] = u

print("\nJarak terpendek dari simpul a:")
for tujuan in simpul:
    # Susun lintasan dengan menelusuri pendahulu dari tujuan ke awal
    lintasan = [tujuan]
    s = tujuan
    while pendahulu[s] is not None:
        s = pendahulu[s]
        lintasan.append(s)
    lintasan.reverse()
    jalur_teks = ""
    for i in range(len(lintasan)):
        if i > 0:
            jalur_teks = jalur_teks + " -> "
        jalur_teks = jalur_teks + lintasan[i]
    print("  a - " + tujuan + " = " + format(jarak[tujuan], ">2") + " (lintasan: " + jalur_teks + ")")

print()
print("  -> Sesuai slide: a-c = 2, a-b = 3, a-d = 8, a-e = 10, a-z = 13.")
