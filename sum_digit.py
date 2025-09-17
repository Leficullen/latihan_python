bilangan = int(input("Masukkan bilangan 3 digit: "))
total = 0

d1 = (bilangan // 100) # mengambil bilangan ratusan
d2 = (bilangan // 10) % 10
d3 = bilangan % 10

print(f"jumlah bilangan digit adalah {d1 + d2 + d3}")