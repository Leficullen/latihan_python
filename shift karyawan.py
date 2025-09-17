jumlah_karyawan = int(input("Masukkan jumlah karyawan: "))
durasi_shift = int(input("Masukkan  durasi shift: "))
hari_periksa = int(input("Hari keberapa yang ingin diperiksa: "))

answer = jumlah_karyawan * durasi_shift % durasi_shift

print(answer)