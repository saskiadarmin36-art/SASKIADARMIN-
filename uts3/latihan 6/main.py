from utils import hitung_total, hitung_pajak

harga_input = input("Masukkan daftar harga barang: ")
daftar_harga = list(map(int, harga_input.split()))

total = hitung_total(daftar_harga)
pajak = hitung_pajak(total)

print("Total pembayaran:", total)
print("Pajak:", pajak)
print("Total setelah pajak:", total + pajak)