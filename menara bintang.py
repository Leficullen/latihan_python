n = int(input("Masukkan angka:"))


for i in range (1, n+1):
    space = n-i
    result = (" "*space) + (" *"*i) + (" "*space)
    print(result)
    space -= 1
for m in range (n-1, 0, -1):
    space = n-m
    result = (" "*space) + (" *"*m) + (" "*space)
    print(result)
    space += 1