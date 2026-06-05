data_pasien = []


def hitung_biaya(umur):
    if umur < 12:
        return 25000
    elif umur < 60:
        return 50000
    return 30000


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