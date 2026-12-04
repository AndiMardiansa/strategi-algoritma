# Penjadwalan Multiprosesor LPT (Longest Processing Time) — Greedy
# Ide: urutkan job dari waktu terlama, lalu berikan tiap job ke
# prosesor yang bebannya paling ringan saat itu.
# LPT TIDAK selalu optimal -- bandingkan dengan brute force.
# Kompleksitas: O(n log n + n*m).

from itertools import product

print("=== Penjadwalan Multiprosesor LPT — Greedy ===\n")

jobs = [3, 5, 6, 10, 11, 14, 15, 18, 20]
m = 3

print("Job (waktu): " + str(jobs))
print("Jumlah prosesor: " + str(m))

terurut = sorted(jobs, reverse=True)
print("Job terurut menurun (LPT): " + str(terurut))

prosesor = [[], [], []]
beban = [0, 0, 0]
for job in terurut:
    # Cari prosesor dengan beban paling ringan
    idx = 0
    for p in range(m):
        if beban[p] < beban[idx]:
            idx = p
    prosesor[idx].append(job)
    beban[idx] = beban[idx] + job

makespan = 0
for b in beban:
    if b > makespan:
        makespan = b

print("\nHasil LPT:")
for p in range(m):
    print("  P" + str(p + 1) + " = " + str(sorted(prosesor[p], reverse=True)) + " (total " + str(beban[p]) + ")")
print("  Makespan LPT = " + str(makespan))

# Solusi optimal dengan brute force (coba semua penempatan job)
terbaik = None
beban_terbaik = None
for penempatan in product(range(m), repeat=len(jobs)):
    beban_coba = [0, 0, 0]
    for i in range(len(jobs)):
        beban_coba[penempatan[i]] = beban_coba[penempatan[i]] + jobs[i]
    makespan_coba = 0
    for b in beban_coba:
        if b > makespan_coba:
            makespan_coba = b
    if terbaik is None or makespan_coba < terbaik:
        terbaik = makespan_coba
        beban_terbaik = []
        for p in range(m):
            daftar = []
            for i in range(len(jobs)):
                if penempatan[i] == p:
                    daftar.append(jobs[i])
            beban_terbaik.append(daftar)

print("\nSolusi optimal (brute force):")
for p in range(m):
    print("  P" + str(p + 1) + " = " + str(sorted(beban_terbaik[p], reverse=True)) + " (total " + str(sum(beban_terbaik[p])) + ")")
print("  Makespan optimal = " + str(terbaik))

print()
print("  -> LPT menghasilkan makespan 35, sedangkan optimal 34")
print("     (misalnya P1=[20,14], P2=[18,11,5], P3=[15,10,6,3]).")
print("     Jadi LPT TIDAK selalu optimal.")
