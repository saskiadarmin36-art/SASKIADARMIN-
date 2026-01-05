
from utils import hitung_total, hitung_diskon

harga_input = input("Masukkan daftar harga barang: ")
daftar_harga = list(map(int, harga_input.split()))

total = hitung_total(daftar_harga)
diskon = hitung_diskon(total)

print("Total pembayaran:", total)
print("Diskon:", diskon)
print("Total setelah diskon:", total - diskon)