# Dictionary Attack pada File ZIP (Brute Force)
# Ide: coba satu per satu kata dari wordlist sebagai password ZIP
# sampai ada yang berhasil membuka arsipnya.
# Demo ini membuat ZIP uji ber-password "rahasia", lalu menyerangnya
# dengan wordlist kecil. Membutuhkan perintah `zip` di sistem.
# Kompleksitas: O(n) dengan n = jumlah kata di wordlist.

import os
import shutil
import subprocess
import tempfile
import zipfile

if shutil.which("zip") is None:
    print("Perintah `zip` tidak tersedia di sistem ini, pembuatan ZIP uji dilewati.")
    print("Cara pemakaian fungsi:")
    print("  crack_zip('file.zip', 'wordlist.txt')")
    print("Fungsi membaca wordlist biner baris demi baris dan mencoba tiap kata sebagai password ZIP.")
else:
    with tempfile.TemporaryDirectory() as tmp:
        zip_path = os.path.join(tmp, "rahasia.zip")
        file_rahasia = os.path.join(tmp, "pesan.txt")
        with open(file_rahasia, "w") as f:
            f.write("Dokumen rahasia.\n")
        subprocess.run(
            ["zip", "-j", "-P", "rahasia", zip_path, file_rahasia],
            check=True,
            capture_output=True,
        )

        wordlist_path = os.path.join(tmp, "wordlist.txt")
        with open(wordlist_path, "wb") as f:
            f.write(b"salah123\nrahasia\nkunci\nbuka123\n")

        print("ZIP uji dibuat, wordlist:", ["salah123", "rahasia", "kunci", "buka123"])

        # Coba tiap kata di wordlist sebagai password
        with open(wordlist_path, "rb") as f:
            kata_sandi = f.read().splitlines()

        hasil = None
        for kata in kata_sandi:
            try:
                with zipfile.ZipFile(zip_path) as zf:
                    with tempfile.TemporaryDirectory() as tmp2:
                        zf.extractall(path=tmp2, pwd=kata)
                hasil = kata.decode("utf-8", errors="replace")
                break
            except (RuntimeError, zipfile.BadZipFile):
                continue

        print("Password ditemukan:", hasil)
        assert hasil == "rahasia"
        print("Demo berhasil: password uji 'rahasia' ditemukan.")
