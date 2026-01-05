import math

# 1. Persegi
def persegi(s):
    keliling = 4 * s
    luas = s * s
    return keliling, luas

# 2. Persegi Panjang
def persegi_panjang(p, l):
    keliling = 2 * (p + l)
    luas = p * l
    return keliling, luas

# 3. Segitiga
def segitiga(alas, tinggi, s1, s2, s3):
    keliling = s1 + s2 + s3
    luas = 0.5 * alas * tinggi
    return keliling, luas

# 4. Jajar Genjang
def jajar_genjang(alas, sisi_miring, tinggi):
    keliling = 2 * (alas + sisi_miring)
    luas = alas * tinggi
    return keliling, luas

# 5. Trapesium
def trapesium(a, b, c, d, tinggi):
    keliling = a + b + c + d
    luas = 0.5 * (a + b) * tinggi
    return keliling, luas

# 6. Layang-layang
def layang_layang(d1, d2, s1, s2):
    keliling = 2 * (s1 + s2)
    luas = 0.5 * d1 * d2
    return keliling, luas

# 7. Belah Ketupat
def belah_ketupat(d1, d2, s):
    keliling = 4 * s
    luas = 0.5 * d1 * d2
    return keliling, luas

# 8. Lingkaran
def lingkaran(r):
    keliling = 2 * math.pi * r
    luas = math.pi * r * r
    return keliling, luas

# 9. Setengah Lingkaran
def setengah_lingkaran(r):
    keliling = math.pi * r + (2 * r)
    luas = 0.5 * math.pi * r * r
    return keliling, luas

# 10. Segi Lima Beraturan
def segi_lima(s):
    keliling = 5 * s
    luas = (5 * s * s) / (4 * math.tan(math.pi / 5))
    return keliling, luas