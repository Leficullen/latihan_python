# input dua bilangan
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukkan bilangan kedua: "))

# cari FPB

# Cara 1
while b != 0:
    temp = b
    b = a % b
    a = temp

# Cara 2
# while b != 0:
#   a, b = b, a % b

# cek hasil
if b == 1:
    print("Coprime")
else:
    print("Not Coprime")