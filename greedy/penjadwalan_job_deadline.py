"""
Penjadwalan Job dengan Deadline (Job Scheduling with Deadlines)
================================================================
Mata kuliah : Strategi Algoritma (IF2211) — Rinaldi Munir, ITB
Topik        : Greedy

Masalah: ada n job, tiap job membutuhkan 1 satuan waktu dan memiliki
deadline d[i] serta profit p[i]. Sebuah job hanya memberi profit bila
dijadwalkan (selesai) sebelum atau tepat pada deadline-nya. Pilih
himpunan job dan jadwalnya sehingga total profit maksimum.

Strategi greedy (sesuai prosedur JobSchedulling2 pada slide):
    1. Urutkan job berdasarkan profit menurun.
    2. Mulai dengan J = {job pertama}.
    3. Untuk tiap job berikutnya (dalam urutan profit menurun),
       tambahkan job itu ke J hanya bila J gabung job itu masih
       LAYAK. Bila tidak layak, job ditolak.
    4. Sebuah himpunan job dikatakan layak bila job-jobnya dapat
       dijadwalkan semua sebelum deadline masing-masing. Uji
       kelayakan: urutkan deadline himpunan itu menaik
       (d1 <= d2 <= ... <= dk); layak bila dan hanya bila
       d[i] >= i untuk setiap i (job ke-i punya slot ke-i).

    Penempatan ke slot: tiap job terpilih ditempatkan pada slot
    kosong PALING AKHIR yang masih <= deadline-nya.

Kompleksitas waktu:
    O(n log n) untuk pengurutan, ditambah O(n^2) untuk uji kelayakan
    yang dilakukan tiap penambahan job (dapat dipercepat menjadi
    O(n log n) dengan disjoint-set / union-find untuk pencarian slot).

Kapan greedy optimal / tidak optimal:
    - OPTIMAL untuk masalah ini: strategi profit-terbesar-dulu
      dengan uji kelayakan di atas selalu menghasilkan total profit
      maksimum (dapat dibuktikan dengan argumen pertukaran).

Hanya memakai Python standard library.
"""


def _layak(himpunan_job):
    """Memeriksa apakah himpunan job dapat dijadwalkan semua sebelum
    deadline masing-masing.

    himpunan_job : list[tuple] — tiap elemen (nama, deadline, profit).
    Layak bila setelah deadline diurutkan menaik, deadline ke-i
    (1-based) >= i.
    """
    tenggat = sorted(job[1] for job in himpunan_job)
    return all(d >= i + 1 for i, d in enumerate(tenggat))


def _bangun_jadwal(terpilih):
    """Menempatkan tiap job terpilih pada slot kosong paling akhir
    yang <= deadline-nya. Mengembalikan list slot (indeks 0 = slot 1).
    Isi slot berupa nama job, atau None bila slot kosong."""
    if not terpilih:
        return []
    maks_slot = max(job[1] for job in terpilih)
    slot = [None] * (maks_slot + 1)  # indeks 1..maks_slot dipakai
    for job in sorted(terpilih, key=lambda j: j[1]):
        for s in range(job[1], 0, -1):
            if slot[s] is None:
                slot[s] = job[0]
                break
    return slot[1:]


def job_scheduling(jobs):
    """Menjadwalkan job dengan strategi greedy (JobSchedulling2).

    Parameter:
        jobs : list[tuple] — tiap elemen (nama, deadline, profit).

    Mengembalikan:
        (terpilih, total_profit, jadwal, riwayat)
        - terpilih     : list job yang diterima.
        - total_profit : jumlah profit job terpilih.
        - jadwal       : list slot; jadwal[i] = nama job pada slot i+1.
        - riwayat      : list (job, diterima?) sesuai urutan
                         pemeriksaan (profit menurun).
    """
    # Urutkan berdasarkan profit menurun.
    terurut = sorted(jobs, key=lambda j: j[2], reverse=True)
    terpilih = []
    riwayat = []
    for job in terurut:
        if _layak(terpilih + [job]):
            terpilih.append(job)
            riwayat.append((job, True))
        else:
            riwayat.append((job, False))
    jadwal = _bangun_jadwal(terpilih)
    total_profit = sum(job[2] for job in terpilih)
    return terpilih, total_profit, jadwal, riwayat


if __name__ == "__main__":
    print("=== Penjadwalan Job dengan Deadline — Greedy ===\n")

    # Contoh 10/11 dari slide: job 1..4.
    # profit  : (50, 10, 15, 30)
    # deadline: (2, 1, 2, 1)
    jobs = [
        (1, 2, 50),
        (2, 1, 10),
        (3, 2, 15),
        (4, 1, 30),
    ]
    print("Job (nama, deadline, profit):")
    for job in jobs:
        print(f"  Job {job[0]}: deadline = {job[1]}, profit = {job[2]}")
    print("\nUrutan pemeriksaan (profit menurun): "
          "Job 1 (50), Job 4 (30), Job 3 (15), Job 2 (10)\n")

    terpilih, total, jadwal, riwayat = job_scheduling(jobs)
    j_sejauh_ini = []
    for job, diterima in riwayat:
        if diterima:
            j_sejauh_ini.append(job[0])
            print(f"  Job {job[0]} (profit {job[2]}, deadline {job[1]}): "
                  f"DITERIMA — J = "
                  f"{{{', '.join(str(nama) for nama in j_sejauh_ini)}}}")
        else:
            print(f"  Job {job[0]} (profit {job[2]}, deadline {job[1]}): "
                  f"DITOLAK — J gabung job {job[0]} tidak layak")

    print(f"\nHimpunan job terpilih J = "
          f"{{{', '.join(str(j[0]) for j in sorted(terpilih, key=lambda j: j[0]))}}}")
    print(f"Total profit = {total}")
    print("Jadwal per slot:")
    for i, nama_job in enumerate(jadwal, start=1):
        print(f"  Slot {i}: Job {nama_job}")
    print("\n  -> Job 3 dan Job 2 ditolak karena J gabung mereka tidak "
          "layak (deadline maksimum hanya 2, tidak cukup untuk 3 job).")
