"""Cryptarithmetic SEND + MORE = MONEY (Brute Force)
====================================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: cari digit berbeda untuk huruf S, E, N, D, M, O, R, Y sehingga
    SEND
  + MORE
  ------
   MONEY

Batasan:
    - Setiap huruf = satu digit berbeda.
    - M = 1, karena jumlah dua bilangan 4 digit menghasilkan
      bilangan 5 digit (maksimum 9999 + 9999 = 19998).
    - S tidak boleh 0 (digit terdepan).

Cara brute force: enumerasi semua permutasi digit untuk huruf-huruf
yang belum diketahui, lalu uji SEND + MORE == MONEY.

Kompleksitas waktu: O(8!) = 40.320 permutasi (dengan M sudah
ditetapkan 1, tinggal 7 huruf dari 9 digit tersisa: 9P7 = 181.440
tanpa penyaringan; dengan S != 0 lebih sedikit lagi).
"""


from itertools import permutations


def pecahkan():
    """Kembalikan dict huruf->digit untuk SEND + MORE = MONEY."""
    huruf = "SENDMORY"  # huruf yang dicari (M sudah diketahui 1)
    digit_tersisa = [d for d in range(10) if d != 1]  # M = 1
    for perm in permutations(digit_tersisa, 7):
        peta = dict(zip("SENDORY", perm))
        peta["M"] = 1
        if peta["S"] == 0:
            continue
        send = 1000 * peta["S"] + 100 * peta["E"] + 10 * peta["N"] + peta["D"]
        more = 1000 * peta["M"] + 100 * peta["O"] + 10 * peta["R"] + peta["E"]
        money = (10000 * peta["M"] + 1000 * peta["O"] + 100 * peta["N"]
                 + 10 * peta["E"] + peta["Y"])
        if send + more == money:
            return peta, send, more, money
    return None


if __name__ == "__main__":
    hasil = pecahkan()
    peta, send, more, money = hasil
    print("Pemetaan huruf -> digit:")
    for huruf in "SENDMORY":
        print(f"  {huruf} = {peta[huruf]}")
    print(f"\nVerifikasi: {send} + {more} = {money}")
