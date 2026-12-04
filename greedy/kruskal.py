"""
Algoritma Kruskal (Minimum Spanning Tree) — Greedy
===================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: diberikan graf tak berarah berbobot, cari spanning tree
dengan total bobot minimum (MST).

Prosedur Kruskal:
    1. Urutkan semua sisi berdasarkan bobot menaik.
    2. Periksa sisi satu per satu (dari yang termurah): tambahkan
       sisi ke T bila sisi itu TIDAK membentuk sirkuit dengan
       sisi-sisi yang sudah ada di T.
    3. Berhenti bila T berisi n - 1 sisi.

    Pemeriksaan sirkuit dilakukan dengan struktur Union-Find
    (disjoint set): dua simpul sudah terhubung bila berada dalam
    komponen yang sama.

Kompleksitas waktu:
    O(E log E) untuk pengurutan sisi, ditambah O(E * alpha(V))
    untuk operasi Union-Find (alpha = invers fungsi Ackermann,
    praktis konstan).

Kapan greedy optimal / tidak optimal:
    - OPTIMAL: algoritma Kruskal selalu menghasilkan MST, dijamin
      oleh sifat potong (cut property) dan sifat sirkuit (cycle
      property): sisi berbobot maksimum pada suatu sirkuit tidak
      pernah menjadi bagian dari MST.

Hanya memakai Python standard library.
"""


class UnionFind:
    """Disjoint set (Union-Find) dengan path compression dan
    union by rank — untuk memeriksa apakah sebuah sisi membentuk
    sirkuit."""

    def __init__(self, elemen):
        self.induk = {e: e for e in elemen}
        self.peringkat = {e: 0 for e in elemen}

    def cari(self, x):
        """Mencari perwakilan (akar) himpunan yang memuat x."""
        if self.induk[x] != x:
            self.induk[x] = self.cari(self.induk[x])
        return self.induk[x]

    def gabung(self, x, y):
        """Menggabungkan himpunan x dan y. Mengembalikan True bila
        keduanya tadinya berbeda himpunan, False bila sudah satu
        himpunan (sisi penghubungnya akan membentuk sirkuit)."""
        akar_x = self.cari(x)
        akar_y = self.cari(y)
        if akar_x == akar_y:
            return False
        if self.peringkat[akar_x] < self.peringkat[akar_y]:
            akar_x, akar_y = akar_y, akar_x
        self.induk[akar_y] = akar_x
        if self.peringkat[akar_x] == self.peringkat[akar_y]:
            self.peringkat[akar_x] += 1
        return True


def kruskal(sisi):
    """Mencari MST dengan algoritma Kruskal.

    Parameter:
        sisi : list[tuple] — tiap elemen (u, v, bobot), graf tak
               berarah. Simpul boleh berupa int atau string.

    Mengembalikan:
        (mst, total_bobot, ditolak) dengan mst = list sisi
        (u, v, bobot) dalam urutan penambahannya, dan ditolak =
        list sisi yang ditolak karena membentuk sirkuit.

    Melempar ValueError bila graf tidak terhubung.
    """
    if not sisi:
        return [], 0, []
    simpul = set()
    for u, v, _ in sisi:
        simpul.add(u)
        simpul.add(v)
    n = len(simpul)

    uf = UnionFind(simpul)
    mst = []
    ditolak = []
    for e in sorted(sisi, key=lambda x: x[2]):
        u, v, _ = e
        if uf.gabung(u, v):
            mst.append(e)
            if len(mst) == n - 1:
                # Semua sisi berikutnya tidak perlu diperiksa lagi
                # untuk MST, tetapi kita tetap mencatat sisanya
                # sebagai "tidak dipakai" bila ingin ditampilkan.
                pass
        else:
            ditolak.append(e)
    if len(mst) < n - 1:
        raise ValueError("Graf tidak terhubung: MST tidak ada.")
    total_bobot = sum(e[2] for e in mst)
    return mst, total_bobot, ditolak


if __name__ == "__main__":
    print("=== Algoritma Kruskal (MST) — Greedy ===\n")

    # Graf yang sama dengan prim.py (Contoh 12/13 dari slide).
    sisi = [
        (1, 2, 10), (3, 6, 15), (4, 6, 20), (2, 6, 25), (1, 4, 30),
        (3, 5, 35), (2, 5, 40), (1, 5, 45), (2, 3, 50), (5, 6, 55),
    ]
    print("Sisi graf diurutkan berdasarkan bobot menaik:")
    for e in sorted(sisi, key=lambda x: x[2]):
        print(f"  {e}")

    mst, total, ditolak = kruskal(sisi)
    print("\nProses Kruskal:")
    for e in sorted(sisi, key=lambda x: x[2]):
        if e in mst:
            print(f"  Sisi ({e[0]}, {e[1]}) bobot {e[2]:>2}: "
                  f"DITERIMA (tidak membentuk sirkuit)")
        else:
            print(f"  Sisi ({e[0]}, {e[1]}) bobot {e[2]:>2}: "
                  f"DITOLAK (membentuk sirkuit)")
    print(f"\nSisi MST      : {[(e[0], e[1]) for e in mst]}")
    print(f"Urutan tambah : {[(e[0], e[1], e[2]) for e in mst]}")
    print(f"Total bobot   : {total}")
    print("  -> MST sama dengan hasil Prim: total 105, sisi "
          "(1,2), (3,6), (4,6), (2,6), (3,5).")
