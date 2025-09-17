angka = int(input("Masukkan angka:"))
angka_terbalik = ""

for i in range (len(str(angka))):
    angka_terbalik = angka_terbalik + str((angka % 10))

print(angka_terbalik)