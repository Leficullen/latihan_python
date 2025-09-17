gaji_awal = int(input("Masukkan gaji awal: "))
TARGET = 2*gaji_awal
PRESENTASE_KENAIKAN = 1.05

tahun = 0

while gaji_awal < TARGET:
    gaji_awal *= 1.05
    tahun += 1
print(f"Pak Alfan butuh {tahun} tahun untuk mendapatkan gaji {TARGET}")