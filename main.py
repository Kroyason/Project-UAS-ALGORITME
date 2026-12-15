from organizers import organizer, organizer_sub
from Logger import baca_log, buat_log


def minta_path():
    path = input("Masukkan path folder: ").strip().strip('"').strip("'")
    if not path:
        print("! Path tidak boleh kosong.")
        return None
    return path


def tampilkan_menu():
    print()
    print("=== FILE ORGANIZER ===")
    print("1. Sortir file di dalam folder")
    print("2. Sortir file termasuk subfolder")
    print("3. Lihat riwayat (log)")
    print("4. Buat file log baru")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            path = minta_path()
            if path:
                organizer(path)
        elif pilihan == "2":
            path = minta_path()
            if path:
                organizer_sub(path)
        elif pilihan == "3":
            baca_log()
        elif pilihan == "4":
            buat_log()
        elif pilihan == "0":
            print("Sampai jumpa!")
            break
        else:
            print("! Pilihan tidak valid, coba lagi.")


if __name__ == "__main__":
    main()
