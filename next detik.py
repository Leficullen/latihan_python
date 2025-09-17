jam = int(input("Jam: "))
menit = int(input("Menit: "))
detik = int(input("Detik: "))
detik += 1

if detik >= 60:
    menit += 1
    detik %= 60
    if menit >= 60:
        jam += 1
        menit %= 60
        if jam >= 24:
            jam%=24
else:
    print(f"tdk valid")
print(f"Waktu satu detik kedepan adalah: {jam, menit, detik}")


    
