from utils import hitung_rata_rata

jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))

for i in range(1, jumlah_mahasiswa + 1):
    nilai_input = input(f"Masukkan nilai mahasiswa {i}: ")
    nilai_input = nilai_input.replace(",", " ")
    daftar_nilai = list(map(int, nilai_input.split()))

    print(f"Rata-rata nilai mahasiswa {i}: {hitung_rata_rata(daftar_nilai)}")