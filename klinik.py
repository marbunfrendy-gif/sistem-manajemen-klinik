# Commit 2 - Rename Variables
data_pasien = []


while True:
    print("\n1. Tambah Pasien")
    print("2. Lihat Pasien")
    print("3. Keluar")

    pilihan = input("Pilih : ")

    if pilihan == "1":
        nama = input("Nama : ")
        umur = int(input("Umur : "))
        keluhan = input("Keluhan : ")

        if umur < 12:
            biaya = 25000
        elif umur < 60:
            biaya = 50000
        else:
            biaya = 30000

        data_pasien.append([nama, umur, keluhan, biaya])

    elif pilihan == "2":
        for pasien in data_pasien:
            print(pasien)

    elif pilihan == "3":
        break