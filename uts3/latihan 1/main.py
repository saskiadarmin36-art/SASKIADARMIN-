from utils import hitung_total

barang1 = int(input("Masukkan harga barang pertama: "))
barang2 = int(input("Masukkan harga barang kedua: "))
barang3 = int(input("Masukkan harga barang ketiga: "))

total_pembayaran = hitung_total(barang1, barang2, barang3)
print("Total pembayaran:", total_pembayaran)