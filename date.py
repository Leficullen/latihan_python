tanggal = int(input("Masukkan tanggal: "))
bulan = int(input("Masukkan bulan: "))
tahun = int(input("Masukkan tahun: "))
jam = int(input("Masukkan jam: "))
menit = int(input("Masukkan menit: "))
menit_tambahan = int(input("Masukkan menit tambahan: "))
menit_update = menit + menit_tambahan



if menit_update >= 60:
    jam += 1
    menit_update %= 60
if jam >= 24:
    tanggal += 1
    jam %= 24
if tanggal >= 30:
    bulan += 1
    tanggal %= 30
if bulan >= 12:
    tahun += 1
    bulan %= 12

print(f"Tanggal baru: {tanggal}-{bulan}-{tahun} {jam}:{menit_update} ")


