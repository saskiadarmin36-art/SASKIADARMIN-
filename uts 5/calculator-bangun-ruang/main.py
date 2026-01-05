from bangun_ruang import *

while True:
    print("\n=== MENU BANGUN RUANG ===")
    print("1. Kubus")
    print("2. Balok")
    print("3. Kerucut")
    print("4. Tabung")
    print("5. Bola")
    print("6. Limas Segiempat")
    print("7. Limas Segitiga")
    print("8. Limas Belah Ketupat")
    print("9. Limas Trapesium")
    print("10. Prisma Segitiga")
    print("11. Keluar")

    pilihan = int(input("Pilih bangun ruang: "))

    if pilihan == 11:
        print("Program dihentikan.")
        break

    elif pilihan == 1:
        sisi = float(input("Masukkan sisi: "))
        v, l = kubus(sisi)
        print("Volume:", v)
        print("Luas permukaan:", l)

    elif pilihan == 2:
        p = float(input("Panjang: "))
        lbr = float(input("Lebar: "))
        t = float(input("Tinggi: "))
        v, l = balok(p, lbr, t)
        print("Volume:", v)
        print("Luas permukaan:", l)

    elif pilihan == 3:
        r = float(input("Jari-jari: "))
        t = float(input("Tinggi: "))
        v, l = kerucut(r, t)
        print("Volume:", v)
        print("Luas permukaan:", l)

    elif pilihan == 4:
        r = float(input("Jari-jari: "))
        t = float(input("Tinggi: "))
        v, l = tabung(r, t)
        print("Volume:", v)
        print("Luas permukaan:", l)

    elif pilihan == 5:
        r = float(input("Jari-jari: "))
        v, l = bola(r)
        print("Volume:", v)
        print("Luas permukaan:", l)

    elif pilihan == 6:
        sisi = float(input("Sisi alas: "))
        t = float(input("Tinggi: "))
        v = limas_segiempat(sisi, t)
        print("Volume:", v)

    elif pilihan == 7:
        luas = float(input("Luas alas: "))
        t = float(input("Tinggi: "))
        v = limas_segitiga(luas, t)
        print("Volume:", v)

    elif pilihan == 8:
        luas = float(input("Luas alas: "))
        t = float(input("Tinggi: "))
        v = limas_belah_ketupat(luas, t)
        print("Volume:", v)

    elif pilihan == 9:
        luas = float(input("Luas alas: "))
        t = float(input("Tinggi: "))
        v = limas_trapesium(luas, t)
        print("Volume:", v)

    elif pilihan == 10:
        luas_alas = float(input("Luas alas segitiga: "))
        t = float(input("Tinggi prisma: "))
        v, l = prisma_segitiga(luas_alas, t)
        print("Volume:", v)
        print("Luas permukaan:", l)

    else:
        print("Pilihan tidak tersedia!")