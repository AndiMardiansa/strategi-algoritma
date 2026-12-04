"""
Algoritma Prim (Minimum Spanning Tree) — Greedy
================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: diberikan graf tak berarah berbobot, cari spanning tree
dengan total bobot minimum (MST).

Prosedur Prim sesuai slide:
    1. Mulai dari sisi berbobot MINIMUM; masukkan kedua simpul
       ujungnya ke dalam T (himpunan simpul yang sudah tercakup).
    2. Berulang kali tambahkan sisi berbobot minimum yang bersisian
       dengan simpul di T (tepat satu ujungnya di T) dan tidak
       membentuk sirkuit, sampai T berisi n - 1 sisi.

Kompleksitas waktu:
    O(E log V) dengan binary heap; implementasi sederhana di bawah
    (memindai semua sisi tiap langkah) berjalan O(V * E).

Kapan greedy optimal / tidak optimal:
    - OPTIMAL: algoritma Prim (seperti Kruskal) selalu menghasilkan
      MST. Ini dijamin oleh sifat potong (cut property): sisi
      berbobot minimum yang melintasi suatu potongan selalu menjadi
      bagian dari suatu MST.

Hanya memakai Python standard library.
"""


def prim(sisi):
    """Mencari MST dengan algoritma Prim (sesuai prosedur slide).

    Parameter:
        sisi : list[tuple] — tiap elemen (u, v, bobot), graf tak
               berarah. Simpul boleh berupa int atau string.

    Mengembalikan:
        (mst, total_bobot) dengan mst = list sisi (u, v, bobot)
        dalam urutan penambahannya.

    Melempar ValueError bila graf tidak terhubung.
    """
    if not sisi:
        return [], 0
    # Kumpulkan semua simpul.
    simpul = set()
    for u, v, _ in sisi:
        simpul.add(u)
        simpul.add(v)
    n = len(simpul)

    # Langkah 1: mulai dari sisi berbobot minimum.
    sisi_terurut = sorted(sisi, key=lambda e: e[2])
    mst = [sisi_terurut[0]]
    dalam_t = {sisi_terurut[0][0], sisi_terurut[0][1]}

    # Langkah 2: tambah sisi termurah yang bersisian dengan T.
    while len(mst) < n - 1:
        kandidat = [e for e in sisi
                    if (e[0] in dalam_t) != (e[1] in dalam_t)]
        if not kandidat:
            raise ValueError("Graf tidak terhubung: MST tidak ada.")
        # Sisi berbobot minimum di antara kandidat.
        e = min(kandidat, key=lambda x: x[2])
        mst.append(e)
        dalam_t.add(e[0])
        dalam_t.add(e[1])

    total_bobot = sum(e[2] for e in mst)
    return mst, total_bobot


if __name__ == "__main__":
    print("=== Algoritma Prim (MST) — Greedy ===\n")

    # Graf Contoh 12/13 dari slide: 6 simpul, sisi tak berarah.
    sisi = [
        (1, 2, 10), (3, 6, 15), (4, 6, 20), (2, 6, 25), (1, 4, 30),
        (3, 5, 35), (2, 5, 40), (1, 5, 45), (2, 3, 50), (5, 6, 55),
    ]
    print("Sisi graf (u, v, bobot):")
    for e in sorted(sisi, key=lambda x: x[2]):
        print(f"  {e}")

    mst, total = prim(sisi)
    print("\nLangkah Prim (mulai dari sisi berbobot minimum):")
    for i, e in enumerate(mst, start=1):
        print(f"  Langkah {i}: tambah sisi ({e[0]}, {e[1]}) "
              f"bobot {e[2]}")
    print(f"\nSisi MST      : {[(e[0], e[1]) for e in mst]}")
    print(f"Total bobot   : {total}")
    print("  -> MST berbobot total 105 (sesuai slide).")
