"""Dictionary Attack File ZIP (Sesuai Kode Slide)
==============================================
Materi: Strategi Algoritma (IF2211) - Brute Force

Cara kerja (sesuai kode pada slide):
    - Baca wordlist biner baris demi baris.
    - Untuk tiap kata sandi, coba ZipFile.extractall(pwd=...).
    - Berhenti saat password ketemu (atau wordlist habis).

tqdm dipakai hanya bila terinstal (try/except ImportError);
jika tidak ada, program tetap jalan tanpa progress bar.

PERHATIAN: file ini hanya untuk pembelajaran dan pengujian pada
file ZIP buatan sendiri. JANGAN dipakai untuk membuka file milik
orang lain tanpa izin. Demo memakai password uji buatan sendiri
("rahasia") pada ZIP uji yang dibuat oleh demo itu sendiri.

Kompleksitas waktu: O(W) -- W = jumlah kata dalam wordlist
(pada kasus terburuk seluruh wordlist dicoba).
"""


import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

try:
    from tqdm import tqdm
except ImportError:  # fallback: tanpa progress bar
    tqdm = None


def crack_zip(zip_path, wordlist_path):
    """Coba tiap password di wordlist pada file ZIP.

    Kembalikan password (str) bila ditemukan, atau None.
    """
    with open(wordlist_path, "rb") as f:
        kata_sandi = f.read().splitlines()

    if tqdm:
        kata_sandi = tqdm(kata_sandi, desc="Mencoba password")
    for kata in kata_sandi:
        try:
            with zipfile.ZipFile(zip_path) as zf:
                # Ekstrak ke direktori sementara agar tidak mengotori
                # direktori kerja dengan file hasil ekstraksi.
                with tempfile.TemporaryDirectory() as tmp:
                    zf.extractall(path=tmp, pwd=kata)
            return kata.decode("utf-8", errors="replace")
        except (RuntimeError, zipfile.BadZipFile):
            # RuntimeError: password salah; lanjut ke kata berikutnya.
            continue
    return None


def _demo():
    """Demo: buat ZIP uji terenkripsi (bila perintah `zip` ada),
    lalu crack dengan wordlist kecil."""
    if shutil.which("zip") is None:
        print("Perintah `zip` tidak tersedia di sistem ini, "
              "pembuatan ZIP uji dilewati.")
        print("Cara pemakaian fungsi:")
        print("  crack_zip('file.zip', 'wordlist.txt')")
        print("Fungsi membaca wordlist biner baris demi baris dan "
              "mencoba tiap kata sebagai password ZIP.")
        return

    with tempfile.TemporaryDirectory() as tmp:
        file_teks = os.path.join(tmp, "pesan.txt")
        with open(file_teks, "w") as f:
            f.write("Ini file uji untuk dictionary attack.\n")
        zip_path = os.path.join(tmp, "uji.zip")
        password_uji = "rahasia"  # password uji buatan sendiri
        subprocess.run(
            ["zip", "-j", "-P", password_uji, zip_path, file_teks],
            check=True, capture_output=True)
        wordlist_path = os.path.join(tmp, "wordlist.txt")
        with open(wordlist_path, "w") as f:
            f.write("salah123\nrahasia\nkunci\nbuka123\n")

        print("ZIP uji dibuat, wordlist:",
              ["salah123", "rahasia", "kunci", "buka123"])
        hasil = crack_zip(zip_path, wordlist_path)
        print("Password ditemukan:", hasil)
        assert hasil == password_uji, "Password uji tidak ditemukan!"
        print("Demo berhasil: password uji 'rahasia' ditemukan.")


if __name__ == "__main__":
    _demo()
