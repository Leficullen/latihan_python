detik = int(input("Masukkan detik: "))

jam = detik // 3600
sisa = detik % 3600

menit = sisa // 60
sisa = sisa % 60

detik  = sisa

print(f"{jam} jam, {menit} menit, {detik} detik")