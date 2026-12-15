from datetime import datetime
from pathlib import Path

FILE_LOG = Path("log_organizer.txt")


def catat_log(status, path_asal, path_tujuan):
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    baris_log = f"[{waktu}] {status} | Asal: {path_asal} -> Tujuan: {path_tujuan}\n"

    with open(FILE_LOG, "a", encoding="utf-8") as file:
        file.write(baris_log)


def baca_log():
    if not FILE_LOG.exists():
        print("! Belum ada riwayat aktivitas yang tercatat.")
        return

    print("=== RIWAYAT PENYORTIRAN FILE (LOG) ===")
    with open(FILE_LOG, "r", encoding="utf-8") as file:
        daftar_baris = file.readlines()

    if len(daftar_baris) == 0:
        print("! File log masih kosong.")
        return

    for nomor, baris in enumerate(daftar_baris, start=1):
        print(f"{nomor}. {baris.strip()}")


def buat_log():
    waktu = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nama_file = Path(f"Log_{waktu}.txt")
    with open(nama_file, "w", encoding="utf-8") as file:
        file.write(f"Log dibuat pada {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print(f"File log baru dibuat: {nama_file}")
