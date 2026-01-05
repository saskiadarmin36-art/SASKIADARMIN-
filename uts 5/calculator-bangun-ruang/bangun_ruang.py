import math

# 1. Kubus
def kubus(s):
    v = s ** 3
    l = 6 * s * s
    return v, l

# 2. Balok
def balok(p, l, t):
    v = p * l * t
    lp = 2 * (p*l + p*t + l*t)
    return v, lp

# 3. Kerucut
def kerucut(r, t):
    v = (1/3) * math.pi * r * r * t
    s = math.sqrt(r*r + t*t)
    lp = math.pi * r * (r + s)
    return v, lp

# 4. Tabung
def tabung(r, t):
    v = math.pi * r * r * t
    lp = 2 * math.pi * r * (r + t)
    return v, lp

# 5. Bola
def bola(r):
    v = (4/3) * math.pi * r ** 3
    lp = 4 * math.pi * r * r
    return v, lp

# 6. Limas Segiempat
def limas_segiempat(sisi, t):
    return (1/3) * sisi * sisi * t

# 7. Limas Segitiga
def limas_segitiga(luas_alas, t):
    return (1/3) * luas_alas * t

# 8. Limas Belah Ketupat
def limas_belah_ketupat(luas_alas, t):
    return (1/3) * luas_alas * t

# 9. Limas Trapesium
def limas_trapesium(luas_alas, t):
    return (1/3) * luas_alas * t

# 10. Prisma Segitiga
def prisma_segitiga(luas_alas, t):
    v = luas_alas * t
    lp = 2 * luas_alas + 3 * t  # versi sederhana
    return v, lp