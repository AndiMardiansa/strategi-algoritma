# Permainan 24 (Brute Force)
# Ide: coba semua permutasi dari 4 kartu, semua kombinasi 3 operator
# (+, -, *, /), dan 5 bentuk tanda kurung. Bila ada yang hasilnya
# tepat 24, itu jawabannya. Pecahan dipakai supaya pembagian
# eksak (misal 8/3). Kompleksitas O(n! * 4^3 * 5).

from fractions import Fraction
from itertools import permutations, product

# --- Cari jawaban untuk satu set 4 kartu ---
# (kode di bawah diulang untuk tiap set kartu)

# Set kartu pertama: (3, 3, 8, 8)
bilangan = (3, 3, 8, 8)
jawaban = None
for a, b, c, d in permutations(bilangan):
    if jawaban is not None:
        break
    fa = Fraction(a)
    fb = Fraction(b)
    fc = Fraction(c)
    fd = Fraction(d)
    for op1, op2, op3 in product("+-*/", repeat=3):
        if jawaban is not None:
            break
        # Bentuk 1: ((a op1 b) op2 c) op3 d
        try:
            v = fa
            if op1 == "+":
                v = v + fb
            elif op1 == "-":
                v = v - fb
            elif op1 == "*":
                v = v * fb
            else:
                v = v / fb
            if op2 == "+":
                v = v + fc
            elif op2 == "-":
                v = v - fc
            elif op2 == "*":
                v = v * fc
            else:
                v = v / fc
            if op3 == "+":
                v = v + fd
            elif op3 == "-":
                v = v - fd
            elif op3 == "*":
                v = v * fd
            else:
                v = v / fd
            if v == 24:
                jawaban = "((" + str(a) + " " + op1 + " " + str(b) + ") " + op2 + " " + str(c) + ") " + op3 + " " + str(d)
        except ZeroDivisionError:
            pass
        # Bentuk 2: (a op1 (b op2 c)) op3 d
        if jawaban is None:
            try:
                v = fb
                if op2 == "+":
                    v = v + fc
                elif op2 == "-":
                    v = v - fc
                elif op2 == "*":
                    v = v * fc
                else:
                    v = v / fc
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if v == 24:
                    jawaban = "(" + str(a) + " " + op1 + " (" + str(b) + " " + op2 + " " + str(c) + ")) " + op3 + " " + str(d)
            except ZeroDivisionError:
                pass
        # Bentuk 3: a op1 ((b op2 c) op3 d)
        if jawaban is None:
            try:
                v = fb
                if op2 == "+":
                    v = v + fc
                elif op2 == "-":
                    v = v - fc
                elif op2 == "*":
                    v = v * fc
                else:
                    v = v / fc
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if v == 24:
                    jawaban = str(a) + " " + op1 + " ((" + str(b) + " " + op2 + " " + str(c) + ") " + op3 + " " + str(d) + ")"
            except ZeroDivisionError:
                pass
        # Bentuk 4: a op1 (b op2 (c op3 d))
        if jawaban is None:
            try:
                v = fc
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if op2 == "+":
                    v = fb + v
                elif op2 == "-":
                    v = fb - v
                elif op2 == "*":
                    v = fb * v
                else:
                    v = fb / v
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if v == 24:
                    jawaban = str(a) + " " + op1 + " (" + str(b) + " " + op2 + " (" + str(c) + " " + op3 + " " + str(d) + "))"
            except ZeroDivisionError:
                pass
        # Bentuk 5: (a op1 b) op2 (c op3 d)
        if jawaban is None:
            try:
                v = fa
                if op1 == "+":
                    v = v + fb
                elif op1 == "-":
                    v = v - fb
                elif op1 == "*":
                    v = v * fb
                else:
                    v = v / fb
                w = fc
                if op3 == "+":
                    w = w + fd
                elif op3 == "-":
                    w = w - fd
                elif op3 == "*":
                    w = w * fd
                else:
                    w = w / fd
                if op2 == "+":
                    v = v + w
                elif op2 == "-":
                    v = v - w
                elif op2 == "*":
                    v = v * w
                else:
                    v = v / w
                if v == 24:
                    jawaban = "(" + str(a) + " " + op1 + " " + str(b) + ") " + op2 + " (" + str(c) + " " + op3 + " " + str(d) + ")"
            except ZeroDivisionError:
                pass

print("(3, 3, 8, 8) -> " + str(jawaban))

# Set kartu kedua: (1, 2, 3, 4)
bilangan = (1, 2, 3, 4)
jawaban = None
for a, b, c, d in permutations(bilangan):
    if jawaban is not None:
        break
    fa = Fraction(a)
    fb = Fraction(b)
    fc = Fraction(c)
    fd = Fraction(d)
    for op1, op2, op3 in product("+-*/", repeat=3):
        if jawaban is not None:
            break
        # Bentuk 1: ((a op1 b) op2 c) op3 d
        try:
            v = fa
            if op1 == "+":
                v = v + fb
            elif op1 == "-":
                v = v - fb
            elif op1 == "*":
                v = v * fb
            else:
                v = v / fb
            if op2 == "+":
                v = v + fc
            elif op2 == "-":
                v = v - fc
            elif op2 == "*":
                v = v * fc
            else:
                v = v / fc
            if op3 == "+":
                v = v + fd
            elif op3 == "-":
                v = v - fd
            elif op3 == "*":
                v = v * fd
            else:
                v = v / fd
            if v == 24:
                jawaban = "((" + str(a) + " " + op1 + " " + str(b) + ") " + op2 + " " + str(c) + ") " + op3 + " " + str(d)
        except ZeroDivisionError:
            pass
        # Bentuk 2: (a op1 (b op2 c)) op3 d
        if jawaban is None:
            try:
                v = fb
                if op2 == "+":
                    v = v + fc
                elif op2 == "-":
                    v = v - fc
                elif op2 == "*":
                    v = v * fc
                else:
                    v = v / fc
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if v == 24:
                    jawaban = "(" + str(a) + " " + op1 + " (" + str(b) + " " + op2 + " " + str(c) + ")) " + op3 + " " + str(d)
            except ZeroDivisionError:
                pass
        # Bentuk 3: a op1 ((b op2 c) op3 d)
        if jawaban is None:
            try:
                v = fb
                if op2 == "+":
                    v = v + fc
                elif op2 == "-":
                    v = v - fc
                elif op2 == "*":
                    v = v * fc
                else:
                    v = v / fc
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if v == 24:
                    jawaban = str(a) + " " + op1 + " ((" + str(b) + " " + op2 + " " + str(c) + ") " + op3 + " " + str(d) + ")"
            except ZeroDivisionError:
                pass
        # Bentuk 4: a op1 (b op2 (c op3 d))
        if jawaban is None:
            try:
                v = fc
                if op3 == "+":
                    v = v + fd
                elif op3 == "-":
                    v = v - fd
                elif op3 == "*":
                    v = v * fd
                else:
                    v = v / fd
                if op2 == "+":
                    v = fb + v
                elif op2 == "-":
                    v = fb - v
                elif op2 == "*":
                    v = fb * v
                else:
                    v = fb / v
                if op1 == "+":
                    v = fa + v
                elif op1 == "-":
                    v = fa - v
                elif op1 == "*":
                    v = fa * v
                else:
                    v = fa / v
                if v == 24:
                    jawaban = str(a) + " " + op1 + " (" + str(b) + " " + op2 + " (" + str(c) + " " + op3 + " " + str(d) + "))"
            except ZeroDivisionError:
                pass
        # Bentuk 5: (a op1 b) op2 (c op3 d)
        if jawaban is None:
            try:
                v = fa
                if op1 == "+":
                    v = v + fb
                elif op1 == "-":
                    v = v - fb
                elif op1 == "*":
                    v = v * fb
                else:
                    v = v / fb
                w = fc
                if op3 == "+":
                    w = w + fd
                elif op3 == "-":
                    w = w - fd
                elif op3 == "*":
                    w = w * fd
                else:
                    w = w / fd
                if op2 == "+":
                    v = v + w
                elif op2 == "-":
                    v = v - w
                elif op2 == "*":
                    v = v * w
                else:
                    v = v / w
                if v == 24:
                    jawaban = "(" + str(a) + " " + op1 + " " + str(b) + ") " + op2 + " (" + str(c) + " " + op3 + " " + str(d) + ")"
            except ZeroDivisionError:
                pass

print("(1, 2, 3, 4) -> " + str(jawaban))
print("Verifikasi: (1+3)*(2+4) =", (1 + 3) * (2 + 4))
