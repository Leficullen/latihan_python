n = int(input("Masukkan Angka: "))
space = n-1


for i in range (1, n+1):
    result = ("  "*space) + (" *"*i)
    print(result)
    space -= 1

