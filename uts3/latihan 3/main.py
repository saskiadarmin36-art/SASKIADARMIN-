
from utils import hitung_rata_rata, cek_kelulusan

nilai_input = input("Masukkan daftar nilai tugas mahasiswa: ")
daftar_nilai = list(map(int, nilai_input.split()))

standar_kelulusan = int(input("Masukkan standar kelulusan: "))

rata_rata = hitung_rata_rata(daftar_nilai)
keterangan = cek_kelulusan(rata_rata, standar_kelulusan)

print("Nilai rata-rata:", rata_rata)
print("Keterangan:", keterangan)