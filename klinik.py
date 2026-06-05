BIAYA_ANAK = 25000
BIAYA_DEWASA = 50000
BIAYA_LANSIA = 30000

data_pasien = []


def hitung_biaya(umur):
    if umur < 12:
        return BIAYA_ANAK

    elif umur < 60:
        return BIAYA_DEWASA

    return BIAYA_LANSIA


while True:
    print("\n1. Tambah Pasien")
    print("2. Lihat Pasien")
    print("3. Keluar")

    pilihan = input("Pilih : ")

    if pilihan == "1":
        nama = input("Nama : ")
        umur = int(input("Umur : "))
        keluhan = input("Keluhan : ")

        biaya = hitung_biaya(umur)

        data_pasien.append([nama, umur, keluhan, biaya])

    elif pilihan == "2":
        for pasien in data_pasien:
            print(pasien)

    elif pilihan == "3":
        break