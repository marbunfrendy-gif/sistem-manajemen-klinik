d=[]

while True:
    print("\n1.Tambah Pasien")
    print("2.Lihat Pasien")
    print("3.Keluar")

    p=input("Pilih : ")

    if p=="1":
        n=input("Nama : ")
        u=int(input("Umur : "))
        k=input("Keluhan : ")

        if u<12:
            c=25000
        elif u<60:
            c=50000
        else:
            c=30000

        d.append([n,u,k,c])

    elif p=="2":
        for x in d:
            print(x)

    elif p=="3":
        break