"""
Algoritma Dijkstra (Single-Source Shortest Path) — Greedy
===========================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: diberikan graf berbobot (bobot sisi >= 0) dan sebuah simpul
asal, cari lintasan terpendek dari simpul asal ke semua simpul lain.

Prosedur Dijkstra sesuai slide:
    1. L[a] = 0 untuk simpul asal a, L[v] = tak hingga untuk
       simpul lainnya; S = himpunan kosong.
    2. Berulang kali: pilih simpul u di luar S dengan L[u] minimum,
       masukkan u ke S, lalu RELAKSASI semua tetangga v di luar S:
       L[v] = min(L[v], L[u] + bobot(u, v)). Bila L[v] berubah,
       catat u sebagai pendahulu (predecessor) v.
    3. Berhenti bila semua simpul sudah masuk S.

Kompleksitas waktu:
    O(V^2) dengan implementasi sederhana (memindai semua simpul
    tiap langkah); O((V + E) log V) dengan binary heap.

Kapan greedy optimal / tidak optimal:
    - OPTIMAL bila semua bobot sisi tidak negatif. Begitu sebuah
      simpul masuk ke S, jaraknya sudah final dan tidak akan
      berubah lagi.
    - TIDAK BERLAKU bila ada sisi berbobot negatif (misalnya
      lintasan terpendek bisa "membaik" lewat sisi negatif setelah
      simpul masuk S). Untuk kasus itu gunakan Bellman-Ford.

Hanya memakai Python standard library.
"""


def dijkstra(graf, asal):
    """Mencari jarak terpendek dari `asal` ke semua simpul.

    Parameter:
        graf : dict — simpul -> list (tetangga, bobot).
               Untuk graf tak berarah, tiap sisi dicantumkan di
               kedua arah.
        asal : simpul awal.

    Mengembalikan:
        (jarak, pendahulu) dengan jarak[v] = jarak terpendek
        asal -> v (float('inf') bila tak terjangkau), dan
        pendahulu[v] = simpul sebelum v pada lintasan terpendek
        (None untuk simpul asal / tak terjangkau).
    """
    if asal not in graf:
        raise ValueError(f"Simpul asal {asal!r} tidak ada di graf.")
    jarak = {s: float("inf") for s in graf}
    pendahulu = {s: None for s in graf}
    jarak[asal] = 0
    belum = set(graf)  # simpul-simpul di luar S
    while belum:
        # Pilih simpul di luar S dengan L minimum.
        u = min(belum, key=lambda s: jarak[s])
        belum.remove(u)
        # Relaksasi tetangga-tetangga u.
        for v, bobot in graf[u]:
            if jarak[u] + bobot < jarak[v]:
                jarak[v] = jarak[u] + bobot
                pendahulu[v] = u
    return jarak, pendahulu


def lintasan(pendahulu, asal, tujuan):
    """Merekonstruksi lintasan terpendek asal -> tujuan lewat
    pendahulu. Mengembalikan list simpul, atau None bila tujuan
    tak terjangkau."""
    if tujuan != asal and pendahulu[tujuan] is None:
        return None
    jalur = []
    simpul = tujuan
    while simpul is not None:
        jalur.append(simpul)
        simpul = pendahulu[simpul]
    jalur.reverse()
    return jalur


def buat_graf_tak_berarah(sisi):
    """Membangun dict adjacency dari list sisi (u, v, bobot)."""
    graf = {}
    for u, v, bobot in sisi:
        graf.setdefault(u, []).append((v, bobot))
        graf.setdefault(v, []).append((u, bobot))
    return graf


if __name__ == "__main__":
    print("=== Algoritma Dijkstra — Greedy ===\n")

    # Graf Contoh 14 dari slide (graf Rosen): sisi tak berarah.
    sisi = [
        ("a", "b", 4), ("a", "c", 2), ("b", "c", 1), ("b", "d", 5),
        ("c", "d", 8), ("c", "e", 10), ("d", "e", 2), ("d", "z", 6),
        ("e", "z", 3),
    ]
    print("Sisi graf (u, v, bobot):")
    for e in sisi:
        print(f"  {e}")

    graf = buat_graf_tak_berarah(sisi)
    jarak, pendahulu = dijkstra(graf, "a")

    print("\nJarak terpendek dari simpul a:")
    for tujuan in ("a", "b", "c", "d", "e", "z"):
        jalur = lintasan(pendahulu, "a", tujuan)
        jalur_teks = " -> ".join(jalur)
        print(f"  a - {tujuan} = {jarak[tujuan]:>2} "
              f"(lintasan: {jalur_teks})")

    print("\n  -> Sesuai slide: a-c = 2, a-b = 3, a-d = 8, "
          "a-e = 10, a-z = 13.")
