"""Permainan 24 (Brute Force)
============================
Materi: Strategi Algoritma (IF2211) - Brute Force

Soal: dari 4 bilangan, susun ekspresi dengan operator +,-,*,/
sehingga hasilnya 24. Setiap bilangan dipakai tepat satu kali.

Cara brute force:
    - Enumerasi semua permutasi dari 4 bilangan (4! = 24).
    - Enumerasi semua kombinasi 3 operator (4^3 = 64).
    - Enumerasi semua bentuk pengurungan (5 bentuk):
        ((a op b) op c) op d
        (a op (b op c)) op d
        a op ((b op c) op d)
        a op (b op (c op d))
        (a op b) op (c op d)

Dipakai fractions.Fraction agar perhitungan eksak (tidak ada
kesalahan pembulatan bilangan float), dan pembagian dengan nol
dilewati.

Kompleksitas waktu: O(4! x 4^3 x 5) = O(1) untuk 4 bilangan
(konstan), tetapi secara umum eksponensial terhadap jumlah bilangan.
"""


from fractions import Fraction
from itertools import permutations, product


def _terapkan(op, x, y):
    """Terapkan operator pada dua Fraction; None jika pembagian nol."""
    if op == "+":
        return x + y
    if op == "-":
        return x - y
    if op == "*":
        return x * y
    if op == "/":
        return None if y == 0 else x / y
    raise ValueError(op)


def cari_24(bilangan):
    """Kembalikan ekspresi string yang bernilai 24, atau None."""
    for a, b, c, d in permutations(bilangan):
        fa, fb, fc, fd = (Fraction(x) for x in (a, b, c, d))
        for op1, op2, op3 in product("+-*/", repeat=3):
            # Bentuk 1: ((a op1 b) op2 c) op3 d
            v = _terapkan(op1, fa, fb)
            if v is not None:
                v = _terapkan(op2, v, fc)
                if v is not None:
                    v = _terapkan(op3, v, fd)
                    if v == 24:
                        return f"(({a} {op1} {b}) {op2} {c}) {op3} {d}"
            # Bentuk 2: (a op1 (b op2 c)) op3 d
            v = _terapkan(op2, fb, fc)
            if v is not None:
                v = _terapkan(op1, fa, v)
                if v is not None:
                    v = _terapkan(op3, v, fd)
                    if v == 24:
                        return f"({a} {op1} ({b} {op2} {c})) {op3} {d}"
            # Bentuk 3: a op1 ((b op2 c) op3 d)
            v = _terapkan(op2, fb, fc)
            if v is not None:
                v = _terapkan(op3, v, fd)
                if v is not None:
                    v = _terapkan(op1, fa, v)
                    if v == 24:
                        return f"{a} {op1} (({b} {op2} {c}) {op3} {d})"
            # Bentuk 4: a op1 (b op2 (c op3 d))
            v = _terapkan(op3, fc, fd)
            if v is not None:
                v = _terapkan(op2, fb, v)
                if v is not None:
                    v = _terapkan(op1, fa, v)
                    if v == 24:
                        return f"{a} {op1} ({b} {op2} ({c} {op3} {d}))"
            # Bentuk 5: (a op1 b) op2 (c op3 d)
            v1 = _terapkan(op1, fa, fb)
            v2 = _terapkan(op3, fc, fd)
            if v1 is not None and v2 is not None:
                v = _terapkan(op2, v1, v2)
                if v == 24:
                    return f"({a} {op1} {b}) {op2} ({c} {op3} {d})"
    return None


if __name__ == "__main__":
    print("(3, 3, 8, 8) ->", cari_24((3, 3, 8, 8)))
    print("(1, 2, 3, 4) ->", cari_24((1, 2, 3, 4)))
    # Verifikasi ekspresi dari materi (salah satu solusi yang benar):
    print("Verifikasi: (1+3)*(2+4) =", (1 + 3) * (2 + 4))
