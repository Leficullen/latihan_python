#meminta input untuk baris, kolom, dan entri ke-x
baris = int(input("N = "))
kolom = int(input("C = "))
x = int(input("Entri ke - : "))

#formula untuk mencari halaman, baris, dan kolom entri ke-x
halaman = (x-1) // (baris*kolom) + 1
kolom_ke = ((x-1) % (baris*kolom)) % kolom + 1
baris_ke = ((x-1) % (baris*kolom)) // kolom + 1

#meanmpilkan hasil pencarian halaman, baris, dan kolom entri ke-x ke layar
print(f"Entri ke - {x} berada pada halaman: {halaman} ")
print(f"Entri ke - {x} berada pada kolom: {kolom_ke} ")
print(f"Entri ke - {x} berada pada baris: {baris_ke} ")