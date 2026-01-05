from utils import total_pembayaran

barang1 = int(input("Masukkan harga barang pertama: "))
barang2 = int(input("Masukkan harga barang kedua: "))
barang3 = int(input("Masukkan harga barang ketiga: "))

total = total_pembayaran(barang1, barang2, barang3)
print("Total pembayaran:", total)