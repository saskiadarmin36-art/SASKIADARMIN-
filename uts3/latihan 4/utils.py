def hitung_total(daftar_harga):
    return sum(daftar_harga)

def hitung_diskon(total):
    if total >= 100000:
        return total * 0.1
    return 0