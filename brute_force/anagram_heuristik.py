"""Anagram dengan Heuristik (Brute Force)
=======================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: cari anagram sebuah kata dari kamus kecil.

Tanpa heuristik: enumerasi semua permutasi huruf kata (n! permutasi
untuk kata sepanjang n), lalu periksa satu per satu apakah ada di kamus.

Dengan heuristik (slide): huruf 'c' dan 'h' selalu berdampingan
sebagai digraf "ch", sehingga permutasi dibuat dengan "ch" sebagai
SATU unit. Untuk kata "charm", unitnya adalah ["ch", "a", "r", "m"]
(4 unit -> 4! = 24 permutasi), jauh lebih sedikit daripada 5! = 120.

Kompleksitas waktu:
    - Tanpa heuristik: O(n! x panjang kata) -- n! permutasi.
    - Dengan heuristik: O((n-1)!) -- satu unit lebih sedikit.
"""


from itertools import permutations


def anagram_tanpa_heuristik(kata, kamus):
    """Cari anagram kata di kamus dengan semua permutasi huruf.
    Kembalikan (daftar anagram, jumlah permutasi yang diperiksa)."""
    hasil = []
    jumlah_permutasi = 0
    for perm in permutations(kata):
        jumlah_permutasi += 1
        kandidat = "".join(perm)
        if kandidat in kamus and kandidat != kata:
            hasil.append(kandidat)
    return hasil, jumlah_permutasi


def anagram_dengan_heuristik(kata, kamus, digraf="ch"):
    """Cari anagram dengan heuristik: digraf dianggap satu unit.
    Kembalikan (daftar anagram, jumlah permutasi yang diperiksa)."""
    if digraf in kata:
        # Pecah kata menjadi unit-unit, digraf sebagai satu unit.
        potongan = []
        sisa = kata
        while sisa:
            if sisa.startswith(digraf):
                potongan.append(digraf)
                sisa = sisa[len(digraf):]
            else:
                potongan.append(sisa[0])
                sisa = sisa[1:]
        unit = potongan
    else:
        unit = list(kata)
    hasil = []
    jumlah_permutasi = 0
    for perm in permutations(unit):
        jumlah_permutasi += 1
        kandidat = "".join(perm)
        if kandidat in kamus and kandidat != kata:
            hasil.append(kandidat)
    return hasil, jumlah_permutasi


if __name__ == "__main__":
    # Kamus hanya berisi kata yang benar-benar ada. Permutasi lain
    # seperti "ramch" dan "archm" BUKAN kata, jadi tidak ada di kamus
    # dan akan ditolak saat diperiksa.
    kamus = {"march", "charm", "match", "ranch"}
    kata = "charm"

    anagram, n_tanpa = anagram_tanpa_heuristik(kata, kamus)
    print(f"Tanpa heuristik: {n_tanpa} permutasi diperiksa, "
          f"anagram ditemukan: {anagram}")

    anagram_h, n_dengan = anagram_dengan_heuristik(kata, kamus)
    print(f"Dengan heuristik 'ch' satu unit: {n_dengan} permutasi "
          f"diperiksa, anagram ditemukan: {anagram_h}")
    print(f"\nKata '{kata}' -> anagram di kamus: {anagram_h}")
