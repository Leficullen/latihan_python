uang = int(input("Masukkan uang: "))

sepuluh_ribu = uang // 10000
sisa = uang % 10000

lima_ribu = sisa // 5000
sisa = sisa % 5000

dua_ribu = sisa // 2000
sisa = sisa % 2000

seribu = sisa // 1000

print(f"uang yang harus diberikan adalah {sepuluh_ribu} lembar Rp10000, {lima_ribu} lembar Rp5000, {dua_ribu} lembar Rp2000, {seribu} lembar Rp1000")