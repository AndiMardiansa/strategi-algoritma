"""
Evaluasi Pohon Ekspresi dengan Divide and Conquer.

Materi : Strategi Algoritma (IF2211) — Divide and Conquer
Sumber : Slide Rinaldi Munir, ITB

Persoalan:
    Diberikan pohon ekspresi biner: simpul dalam berisi operator
    ('+', '-', '*', '/', '^') dan simpul daun berisi operand
    (angka). Evaluasi nilai ekspresi yang dinyatakan oleh pohon.

Ide Divide and Conquer:
    - Divide   : Bagi pohon menjadi upa-pohon kiri dan upa-pohon
                 kanan dari simpul akar.
    - Conquer  : Evaluasi tiap upa-pohon secara rekursif.
                 Basis rekursi: simpul daun (left dan right None)
                 -> kembalikan nilai operand-nya.
    - Combine  : Gabungkan kedua hasil sesuai operator pada simpul
                 akar: hasil_kiri <operator> hasil_kanan.

Catatan sesuai slide:
    - Pembagian dengan penyebut 0 tidak diizinkan (raise ValueError).
    - Pangkat '^' dengan basis 0 dan pangkat 0 sekaligus (0**0)
      tidak diizinkan (raise ValueError).

Kompleksitas waktu: O(n), dengan n jumlah simpul pohon, karena
setiap simpul dikunjungi tepat satu kali.
"""

from typing import Optional, Union


class Node:
    """
    Simpul pohon ekspresi.

    Atribut:
        info : operator ('+', '-', '*', '/', '^') untuk simpul dalam,
               atau operand (angka) untuk simpul daun.
        left : anak kiri (Node atau None; None untuk daun).
        right: anak kanan (Node atau None; None untuk daun).
    """

    def __init__(self, info: Union[str, int, float],
                 left: Optional["Node"] = None,
                 right: Optional["Node"] = None):
        self.info = info
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        if self.left is None and self.right is None:
            return f"Node({self.info!r})"
        return f"Node({self.info!r}, {self.left!r}, {self.right!r})"


def evaluasi(node: Node) -> Union[int, float]:
    """
    Mengevaluasi pohon ekspresi secara rekursif (divide and conquer).

    Parameter:
        node: akar (atau sub-akar) pohon ekspresi.

    Mengembalikan:
        Nilai hasil evaluasi ekspresi.

    Melempar:
        ValueError: bila pembagi (penyebut) bernilai 0, atau bila
            pangkat '^' berupa 0**0 (basis dan pangkat sama-sama 0),
            sesuai catatan slide.

    Kompleksitas waktu: O(n), n = jumlah simpul pohon.
    """
    if node is None:
        raise ValueError("Pohon ekspresi tidak boleh kosong (node None).")

    # Basis rekursi: simpul daun -> kembalikan operand-nya.
    if node.left is None and node.right is None:
        return node.info

    # Divide: bagi ke upa-pohon kiri dan kanan.
    # Conquer: evaluasi tiap upa-pohon secara rekursif.
    nilai_kiri = evaluasi(node.left)
    nilai_kanan = evaluasi(node.right)

    # Combine: gabungkan sesuai operator pada simpul ini.
    operator = node.info
    if operator == "+":
        return nilai_kiri + nilai_kanan
    if operator == "-":
        return nilai_kiri - nilai_kanan
    if operator == "*":
        return nilai_kiri * nilai_kanan
    if operator == "/":
        if nilai_kanan == 0:
            raise ValueError("Pembagian dengan penyebut 0 tidak diizinkan.")
        return nilai_kiri / nilai_kanan
    if operator == "^":
        if nilai_kiri == 0 and nilai_kanan == 0:
            raise ValueError("0**0 tidak diizinkan.")
        return nilai_kiri ** nilai_kanan

    raise ValueError(f"Operator tidak dikenal: {operator!r}")


if __name__ == "__main__":
    # Contoh slide: (5+7)/(8-2)*(4^2) = 32
    # Pohon: akar '*', anak kiri '/' (anak kiri '+' dengan daun 5,7;
    # anak kanan '-' dengan daun 8,2), anak kanan '^' (daun 4,2).
    pohon_contoh = Node(
        "*",
        Node("/", Node("+", Node(5), Node(7)),
             Node("-", Node(8), Node(2))),
        Node("^", Node(4), Node(2)),
    )
    print("Contoh slide: (5+7)/(8-2)*(4^2)")
    print(f"  Hasil evaluasi = {evaluasi(pohon_contoh)}  (diharapkan 32)")

    # Demo kedua: (10-4)*(2+3) = 30
    pohon_kedua = Node(
        "*",
        Node("-", Node(10), Node(4)),
        Node("+", Node(2), Node(3)),
    )
    print("\nDemo kedua: (10-4)*(2+3)")
    print(f"  Hasil evaluasi = {evaluasi(pohon_kedua)}  (diharapkan 30)")

    # Demo ketiga: ekspresi daun tunggal 42 -> 42
    pohon_tunggal = Node(42)
    print("\nDemo ketiga: daun tunggal 42")
    print(f"  Hasil evaluasi = {evaluasi(pohon_tunggal)}  (diharapkan 42)")

    # Demo penanganan kasus yang tidak diizinkan (sesuai catatan slide).
    print("\nDemo kasus tidak diizinkan:")
    try:
        evaluasi(Node("/", Node(1), Node(0)))
    except ValueError as e:
        print(f"  1/0 -> ValueError: {e}")
    try:
        evaluasi(Node("^", Node(0), Node(0)))
    except ValueError as e:
        print(f"  0^0 -> ValueError: {e}")
