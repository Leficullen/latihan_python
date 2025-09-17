import turtle as t

# ======================================================================
# JANGAN UBAH BAGIAN INI
# RESEP DAN HARGA
# ======================================================================

# RESEP UNTUK 1 ROTI COKLAT
tepung_roti_coklat = 150      # gram
coklat_roti_coklat = 40       # gram
susu_roti_coklat = 100        # ml
mentega_roti_coklat = 30      # gram
gula_roti_coklat = 50         # gram
telur_roti_coklat = 1         # butir

# RESEP UNTUK 1 BROWNIES
tepung_brownies = 100         # gram
coklat_brownies = 200         # gram
susu_brownies = 0             # ml (brownies tidak pakai susu)
mentega_brownies = 100        # gram
gula_brownies = 150           # gram
telur_brownies = 2            # butir

# HARGA JUAL
harga_brownies = 40000
harga_roti = 15000

# ======================================================================
# JANGAN UBAH BAGIAN INI
# Meminta input dari supplier
# ======================================================================
print("==== TOKO ROTI SOFITA ====")
print()
print("Silakan masukkan jumlah bahan yang tersedia hari ini:")

tepung = int(float(input("Tepung (Kg): "))*1000)
coklat = int(float(input("Coklat (Kg): "))*1000)
susu = int(float(input("Susu (liter): "))*1000)
mentega = int(float(input("mentega (Kg): "))*1000)
gula = int(float(input("Gula Pasir (Kg): "))*1000)
telur = int(input("Telur (butir): "))

# ======================================================================
# TODO: Lengkapi kode di bagian ini
# LOGIKA PRODUKSI DAN PENDAPATAN
# TIP: Anda dapat memanfaatkan fungsi min(x,y,z,...) disini untuk mencari nilai paling kecil antara x,y,z,...
tepung_brownies_tersedia = tepung // tepung_brownies #
coklat_brownies_tersedia = coklat // coklat_brownies 
mentega_brownies_tersedia = mentega // mentega_brownies 
gula_brownies_tersedia = gula // gula_brownies 
telur_brownies_tersedia = telur // telur_brownies 

jumlah_brownies = min(tepung_brownies_tersedia, coklat_brownies_tersedia, mentega_brownies_tersedia, gula_brownies_tersedia, telur_brownies_tersedia)

tepung_brownies_sisa = tepung - (tepung_brownies_tersedia * tepung_brownies)
coklat_brownies_sisa = coklat - (coklat_brownies_tersedia * coklat_brownies)
mentega_brownies_sisa = mentega - (mentega_brownies_tersedia * mentega_brownies)
gula_brownies_sisa = gula - (gula_brownies_tersedia * gula_brownies)
telur_brownies_sisa = telur - (telur_brownies_tersedia * telur_brownies)

tepung_roti_tersedia = tepung_brownies_sisa // tepung_roti_coklat 
coklat_roti_tersedia = coklat_brownies_sisa // coklat_roti_coklat 
susu_roti_tersedia = susu // susu_roti_coklat
mentega_roti_tersedia = mentega_brownies_sisa // mentega_roti_coklat 
gula_roti_tersedia = gula_brownies_sisa // gula_roti_coklat 
telur_roti_tersedia = telur_brownies_sisa // telur_roti_coklat 


jumlah_roti = min(tepung_roti_tersedia, coklat_roti_tersedia, mentega_roti_tersedia, gula_roti_tersedia, telur_roti_tersedia, susu_roti_tersedia)

print(f"Produksi hari ini adalah {jumlah_brownies} brownies dan {jumlah_roti} roti")


pendapatan = (jumlah_roti * harga_brownies) + (jumlah_brownies* harga_roti)
tabungan = 0

print(f"Pendapatan hari ini adalah: {pendapatan}")

if pendapatan > 300000:
    tabungan = (pendapatan * 40/100) // 16500
else:
    tabungan = "Tidak ada uang yang ditabung dalam USD"

print(tabungan)
# ======================================================================

# ======================================================================
# TODO: Lengkapi kode di bagian ini
# Membuat Pie Chart dengan Turtle
# Hanya menggambar jika ada produk yang terjual
# TIP: Anda dapat memanfaatkan method turtle circle(radius, extent) disini
import turtle as t
warna_brownies = 'maroon'
warna_roti = 'steelblue'
t.penup()
t.goto(0,-100)
t.pendown()

radius = min(100, 200, 300, 50)
t.begin_fill()
t.fillcolor("orange")
t.circle(radius, 45)
t.left(90)
t.forward(radius)
t.goto(0,0)
t.end_fill()

radius = min(100, 200, 300, 50)
t.begin_fill()
t.fillcolor("orange")
t.circle(radius, 45)
t.left(90)
t.forward(radius)
t.goto(0,0)
t.end_fill()
t.exitonclick()

# ======================================================================

# TODO
