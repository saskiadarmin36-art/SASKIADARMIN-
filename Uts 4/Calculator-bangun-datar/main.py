from bangun_datar import *

while True:
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Jajar Genjang")
    print("5. Trapesium")
    print("6. Layang-Layang")
    print("7. Belah Ketupat")
    print("8. Lingkaran")
    print("9. Setengah Lingkaran")
    print("10. Segi Lima Beraturan")
    print("11. Keluar")

    pilih = input("Pilih bangun datar: ")

    if pilih == "11":
        print("Program dihentikan")
        break

    elif pilih == "1":
        s = float(input("Masukkan sisi: "))
        k, l = persegi(s)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "2":
        p = float(input("Masukkan panjang: "))
        lbr = float(input("Masukkan lebar: "))
        k, l = persegi_panjang(p, lbr)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "3":
        a = float(input("Masukkan alas: "))
        t = float(input("Masukkan tinggi: "))
        s1 = float(input("Sisi 1: "))
        s2 = float(input("Sisi 2: "))
        s3 = float(input("Sisi 3: "))
        k, l = segitiga(a, t, s1, s2, s3)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "4":
        a = float(input("Alas: "))
        s = float(input("Sisi miring: "))
        t = float(input("Tinggi: "))
        k, l = jajar_genjang(a, s, t)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "5":
        a = float(input("Sisi atas: "))
        b = float(input("Sisi bawah: "))
        c = float(input("Sisi kiri: "))
        d = float(input("Sisi kanan: "))
        t = float(input("Tinggi: "))
        k, l = trapesium(a, b, c, d, t)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "6":
        d1 = float(input("Diagonal 1: "))
        d2 = float(input("Diagonal 2: "))
        s1 = float(input("Sisi 1: "))
        s2 = float(input("Sisi 2: "))
        k, l = layang_layang(d1, d2, s1, s2)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "7":
        d1 = float(input("Diagonal 1: "))
        d2 = float(input("Diagonal 2: "))
        s = float(input("Sisi: "))
        k, l = belah_ketupat(d1, d2, s)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "8":
        r = float(input("Jari-jari: "))
        k, l = lingkaran(r)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "9":
        r = float(input("Jari-jari: "))
        k, l = setengah_lingkaran(r)
        print("Keliling:", k)
        print("Luas:", l)

    elif pilih == "10":
        s = float(input("Masukkan sisi: "))
        k, l = segi_lima(s)
        print("Keliling:", k)
        print("Luas:", l)

    else:
        print("Pilihan tidak tersedia!")

    print()