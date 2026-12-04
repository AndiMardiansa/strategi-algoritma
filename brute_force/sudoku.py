# Sudoku Solver (Brute Force dengan Backtracking)
# Ide: isi sel kosong satu per satu dari kiri ke kanan, atas ke
# bawah. Tiap sel dicoba angka 1..9 yang aman (tidak ada angka
# sama di baris, kolom, dan kotak 3x3 yang sama). Kalau suatu sel
# tidak punya angka yang aman, mundur satu sel dan coba angka
# berikutnya di sel itu. Mundur-maju ini dilakukan dengan indeks
# posisi yang naik dan turun -- itulah backtracking.
# Dalam kasus terburuk kompleksitasnya eksponensial, O(9^k)
# dengan k = jumlah sel kosong.

puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

solusi_benar = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]

print("Puzzle:")
for baris in puzzle:
    teks = ""
    for x in baris:
        teks = teks + str(x) + " "
    print(teks[:-1])

# Kumpulkan semua sel kosong (baris, kolom)
kosong = []
for b in range(9):
    for k in range(9):
        if puzzle[b][k] == 0:
            kosong.append([b, k])

# coba[pos] = angka yang sedang dicoba di sel kosong ke-pos
coba = []
for i in range(len(kosong)):
    coba.append(0)

pos = 0
while pos < len(kosong):
    b = kosong[pos][0]
    k = kosong[pos][1]

    # Lanjutkan mencoba angka dari coba[pos] + 1 sampai 9
    angka = coba[pos] + 1
    ketemu = False
    while angka <= 9:
        # Cek apakah angka aman di baris b
        aman = True
        for kk in range(9):
            if puzzle[b][kk] == angka:
                aman = False
        # Cek kolom k
        for bb in range(9):
            if puzzle[bb][k] == angka:
                aman = False
        # Cek kotak 3x3
        bb_awal = 3 * (b // 3)
        kk_awal = 3 * (k // 3)
        for bb in range(bb_awal, bb_awal + 3):
            for kk in range(kk_awal, kk_awal + 3):
                if puzzle[bb][kk] == angka:
                    aman = False
        if aman:
            ketemu = True
            break
        angka = angka + 1

    if ketemu:
        # Angka cocok, isi sel ini lalu maju ke sel kosong berikutnya
        puzzle[b][k] = angka
        coba[pos] = angka
        pos = pos + 1
    else:
        # Tidak ada angka yang cocok, kosongkan sel ini dan mundur
        coba[pos] = 0
        puzzle[b][k] = 0
        pos = pos - 1

berhasil = pos == len(kosong)

print("\nSolusi ditemukan:", berhasil)
for baris in puzzle:
    teks = ""
    for x in baris:
        teks = teks + str(x) + " "
    print(teks[:-1])

# Periksa: tiap baris, kolom, dan kotak 3x3 harus berisi angka 1..9
valid = True
for b in range(9):
    for angka in range(1, 10):
        if angka not in puzzle[b]:
            valid = False
for k in range(9):
    for angka in range(1, 10):
        ada = False
        for b in range(9):
            if puzzle[b][k] == angka:
                ada = True
        if not ada:
            valid = False
for bb_awal in range(0, 9, 3):
    for kk_awal in range(0, 9, 3):
        for angka in range(1, 10):
            ada = False
            for bb in range(bb_awal, bb_awal + 3):
                for kk in range(kk_awal, kk_awal + 3):
                    if puzzle[bb][kk] == angka:
                        ada = True
            if not ada:
                valid = False

print("\nSolusi valid (tiap baris/kolom/kotak berisi 1..9):", valid)
print("Solusi sama dengan solusi yang diharapkan:", puzzle == solusi_benar)
