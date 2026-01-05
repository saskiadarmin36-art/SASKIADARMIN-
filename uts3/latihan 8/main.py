from utils import hitung_total

jumlah_konsumen = int(input("Masukkan jumlah konsumen: "))

for i in range(1, jumlah_konsumen + 1):
    harga_input = input(f"Masukkan harga konsumen {i}: ")
    daftar_harga = list(map(int, harga_input.split()))
    print(f"Total pembayaran konsumen {i}: {hitung_total(daftar_harga)}")