# Strategi Algoritma

Kumpulan implementasi Python dari algoritma-algoritma pada bahan kuliah **IF2211 Strategi Algoritma** (Rinaldi Munir, Program Studi Teknik Informatika, STEI ITB):

- Brute Force — Bagian 1 (2026) dan Bagian 2 (2022)
- Greedy — Bagian 1 (2021) dan Bagian 2 (2026)
- Divide and Conquer — Bagian 1 (2021)

Setiap algoritma diimplementasikan mengikuti pseudocode/langkah di slide, lengkap dengan contoh dari materi. Semua file memakai Python standar library saja (tanpa dependensi tambahan) dan bisa langsung dijalankan.

Kode ditulis dengan gaya prosedural sederhana tanpa fungsi, supaya mudah dibaca dan diikuti langkah demi langkah. Pengecualian: perkalian matriks D&C dan Strassen memakai fungsi rekursif, karena itulah cara natural menulis kedua algoritma itu — versi tanpa fungsi malah jadi susah dibaca.

## Cara menjalankan

Butuh Python 3.10 atau lebih baru. Jalankan file mana pun langsung, contoh:

```bash
python3 brute_force/tsp.py
python3 greedy/dijkstra.py
python3 divide_and_conquer/perpangkatan.py
```

Setiap file langsung menjalankan contoh dari materi dan mencetak hasilnya.

## Isi repo

### Brute Force (`brute_force/`)

| File | Algoritma |
| --- | --- |
| `cari_elemen_terbesar.py` | Mencari elemen terbesar — O(n) |
| `pencarian_beruntun.py` | Sequential search — O(n) |
| `pangkat.py` | Perpangkatan a^n — O(n) |
| `faktorial.py` | Faktorial n! — O(n) |
| `perkalian_matriks.py` | Perkalian matriks n×n — O(n^3) |
| `uji_prima.py` | Uji bilangan prima (versi slide O(n) dan versi perbaikan O(√n)) |
| `selection_sort.py` | Selection sort — O(n^2) |
| `bubble_sort.py` | Bubble sort — O(n^2) |
| `evaluasi_polinom.py` | Evaluasi polinom (brute force O(n^2) dan versi perbaikan O(n)) |
| `pencocokan_string.py` | Pencocokan string brute force — O(mn) |
| `titik_terdekat.py` | Pasangan titik terdekat (closest pair) — O(n^2) |
| `sudoku.py` | Solver Sudoku (backtracking) |
| `cryptarithmetic.py` | SEND + MORE = MONEY (9567 + 1085 = 10652) |
| `permainan_24.py` | 24 Game (mis. 3,3,8,8 → 8/(3−8/3) = 24) |
| `tsp.py` | Travelling Salesperson Problem, exhaustive search — tur optimal bobot 32 |
| `knapsack_01.py` | 0/1 Knapsack, exhaustive search — optimal keuntungan 80 |
| `penugasan.py` | Persoalan penugasan (assignment problem) — biaya minimum 13 |
| `partisi.py` | Persoalan partisi (bagi dua himpunan sama jumlah) |
| `bujursangkar_ajaib.py` | Bujursangkar ajaib 3×3 — ke-8 solusi, jumlah tiap baris/kolom/diagonal 15 |
| `anagram_heuristik.py` | Anagram dengan heuristik "ch" (charm → march) |
| `puzzle_8.py` | Fungsi heuristik 8-puzzle (jumlah ubin salah tempat) |
| `max_subarray.py` | Sub-sequence maksimum / maximum subarray (Soal UTS 2014) |
| `spbu.py` | Pemberhentian SPBU minimum (Soal UTS 2011) — 3 pemberhentian |
| `serangan_kunci.py` | Perhitungan ruang kunci DES 56-bit (hanya perhitungan, bukan serangan nyata) |
| `dictionary_attack_zip.py` | Dictionary attack password ZIP (sesuai kode contoh di slide) |

### Greedy (`greedy/`)

| File | Algoritma |
| --- | --- |
| `penukaran_uang.py` | Coin exchange (termasuk contoh tandingan greedy yang tidak optimal) |
| `activity_selection.py` | Activity selection (strategi waktu selesai dan durasi tersingkat) |
| `minimisasi_waktu_sistem.py` | Minimisasi waktu di dalam sistem / SPT (T = 29 untuk t = 5,10,3) |
| `knapsack_integer.py` | Integer knapsack — greedy by profit, by weight, by density |
| `knapsack_fractional.py` | Fractional knapsack — greedy by density (optimal) |
| `penjadwalan_job_deadline.py` | Job scheduling with deadlines — J = {1,4}, profit 80 |
| `prim.py` | Algoritma Prim (MST, bobot total 105) |
| `kruskal.py` | Algoritma Kruskal (MST, bobot total 105) |
| `dijkstra.py` | Algoritma Dijkstra (dari a: c=2, b=3, d=8, e=10, z=13) |
| `lpt_multiprocessor.py` | Penjadwalan multiprosesor LPT (makespan 35, optimal 34) |
| `penjadwalan_ruang_kuliah.py` | Penjadwalan ruang kuliah minimum (4 ruang untuk 10 kuliah) |

### Divide and Conquer (`divide_and_conquer/`)

| File | Algoritma |
| --- | --- |
| `min_maks.py` | MinMaks — brute force (2n−2 perbandingan) dan D&C (3n/2−2) |
| `perpangkatan.py` | Perpangkatan a^n — Exp1 brute force, Exp2 D&C naif, Exp3 D&C (O(log n)) |
| `perkalian_matriks_dc.py` | Perkalian matriks D&C — belah kuadran, 8 perkalian rekursif, O(n^3) |
| `strassen.py` | Perkalian matriks Strassen — belah kuadran, 7 perkalian rekursif, O(n^2.81) |
| `evaluasi_pohon_ekspresi.py` | Evaluasi pohon ekspresi — (5+7)/(8−2)×(4²) = 32 |

## Pengujian (`pengujian/`)

Tugas pengganti kuliah: tiap program diuji dengan data kelipatan sepuluh (10 s.d. 1.000.000), lalu dibuat grafik fungsi perbandingannya. Setiap script menyimpan hasil mentahnya ke CSV dan grafiknya ke PNG di folder yang sama, dan bisa dijalankan ulang langsung:

```bash
python3 pengujian/uji_minmaks.py
python3 pengujian/uji_pangkat.py
python3 pengujian/uji_matriks.py
```

Butuh `matplotlib` untuk grafiknya (`pip install matplotlib`). Waktu diukur 3 kali dan diambil yang tercepat.

| File | Yang diuji |
| --- | --- |
| `uji_minmaks.py` | Min-Maks BF vs D&C, n = 10, 100, 1.000, 10.000, 100.000, 1.000.000 |
| `uji_pangkat.py` | Pangkat 2^n BF vs D&C, n = 10, 100, 1.000, 10.000, 100.000, 1.000.000 |
| `uji_matriks.py` | Perkalian matriks BF vs D&C vs Strassen, n = 10, 20, 40, 80, 160, 320 |

Catatan soal skala ujinya: "10 s.d. 1 juta" dipakai apa adanya untuk Min-Maks dan Pangkat (n = jumlah data / pangkat). Untuk matriks, n = ukuran sisi matriks — matriks 1.000.000×1.000.000 tidak mungkin disimpan, jadi dipakai n = 10 s.d. 320 (matriks dipadatkan ke pangkat 2 terdekat: 10→16, …, 320→512). Untuk pangkat, waktu diukur dengan modulus 1.000.000.007 supaya angka tidak membesar sampai ratusan ribu digit — yang diukur kecepatan algoritmanya, jumlah perkaliannya tetap sama.

Hasil uji (mesin pengujian, waktu bisa beda di mesin lain — angka pastinya ada di CSV):

- **Min-Maks, n = 1.000.000:** BF 1.999.998 perbandingan (0,31 detik), D&C 1.499.998 perbandingan (0,38 detik). D&C menang jumlah perbandingan (3n/2−2 vs 2n−2), tapi di Python murni waktunya sedikit lebih lama karena overhead membuat list pasangan.
- **Pangkat 2^n, n = 1.000.000:** BF 1.000.000 perkalian (0,24 detik), D&C (Exp3) 27 perkalian (0,00001 detik). Exp2 D&C naif justru paling boros: 2.048.575 perkalian.
- **Matriks, n = 320:** BF 3,19 detik, D&C 11,06 detik, Strassen 9,65 detik. Di Python murni, BF masih paling cepat pada ukuran ini — overhead pemotongan dan penjumlahan matriks D&C/Strassen mendominasi, dan keunggulan asimtotik Strassen (O(n^2.81)) baru terasa pada matriks yang jauh lebih besar atau implementasi yang teroptimasi. Strassen sudah mulai menyalip D&C di n = 320.

## Catatan

- **Koreksi slide (Greedy Bag 1, Contoh 8 integer knapsack):** vektor optimal yang tertulis di slide, X = (0,1,1,0,0,0), hanya memberi bobot 95 dan profit 53 — tidak cocok dengan bobot 100 dan profit 55 yang tertulis. Brute force membuktikan optimum yang benar adalah X = (0,1,1,0,0,1) (objek 2, 3, dan 6): bobot 50+45+5 = 100, profit 35+18+2 = 55. Catatan ini juga ada di output demo `knapsack_integer.py`.
- **Tidak diimplementasikan karena isinya tidak ada di PDF:** Soal Latihan 3 (Greedy Bagian 2) dan Soal UTS 2019 (Brute Force Bagian 2) — di file PDF hanya ada judulnya tanpa isi soal.
- **Hanya disebutkan namanya di slide tanpa pembahasan/pseudocode**, sehingga tidak diimplementasikan: kode Huffman, pecahan Mesir (Egyptian fraction), mergesort, quicksort, closest pair versi D&C, convex hull, perkalian bilangan bulat besar versi D&C, serta teka-teki Crossword, Kakurasu, Futoshiki, dan Kakuro.
- `serangan_kunci.py` hanya menghitung besar ruang kunci DES (2^56) dan estimasi waktunya — serangan exhaustive key search yang sebenarnya tidak mungkin dijalankan.
- `dictionary_attack_zip.py` mengikuti kode contoh di slide (mencoba password dari wordlist ke file ZIP). Demo-nya membuat ZIP uji dan wordlist kecil sendiri, lalu menemukan password uji tersebut.

## Sumber

Bahan kuliah IF2211 Strategi Algoritma oleh Rinaldi Munir, Program Studi Teknik Informatika, Sekolah Teknik Elektro dan Informatika, ITB.
