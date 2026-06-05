BIAYA_ANAK = 25000
BIAYA_DEWASA = 50000
BIAYA_LANSIA = 30000


def hitung_biaya(umur):
    if umur < 12:
        return BIAYA_ANAK

    if umur < 60:
        return BIAYA_DEWASA

    return BIAYA_LANSIA


def tambah_pasien(data_pasien):
    nama = input("Nama Pasien : ")
    umur = int(input("Umur Pasien : "))
    keluhan = input("Keluhan Pasien : ")

    biaya = hitung_biaya(umur)

    data_pasien.append({
        "nama": nama,
        "umur": umur,
        "keluhan": keluhan,
        "biaya": biaya
    })

    print("Data pasien berhasil ditambahkan.")


def tampilkan_pasien(data_pasien):
    if not data_pasien:
        print("Belum ada data pasien.")
        return

    print("\n=== DATA PASIEN ===")

    for pasien in data_pasien:
        print(f"Nama     : {pasien['nama']}")
        print(f"Umur     : {pasien['umur']}")
        print(f"Keluhan  : {pasien['keluhan']}")
        print(f"Biaya    : Rp{pasien['biaya']:,}")
        print("-" * 30)


def main():
    data_pasien = []

    while True:
        print("\n=== SISTEM KLINIK ===")
        print("1. Tambah Pasien")
        print("2. Tampilkan Pasien")
        print("3. Keluar")

        pilihan = input("Pilih Menu : ")

        if pilihan == "1":
            tambah_pasien(data_pasien)

        elif pilihan == "2":
            tampilkan_pasien(data_pasien)

        elif pilihan == "3":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()