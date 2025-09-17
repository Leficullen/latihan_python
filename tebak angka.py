import random #pseudo random, komputer tidak bisa secara pasti menghasilkan angka random

m = random.randint(1,10)

n = int(input("Masukkan angka (1-10): "))

while n != m:
    if n > m:
        print("Terlalu tinggi")
    elif n < m:
        print("Terlalu rendah")
    n = int(input("Masukkan angka (1-10): "))
     
print("Tebakan anda benar!")