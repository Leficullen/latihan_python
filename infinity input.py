sum_num = 0
multiple_num = 1

while True:
    angka_num = (input("Masukkan angka: "))
    if angka_num != "STOP":
        if int(angka_num) % 2 == 1:
            sum_num = sum_num + int(angka_num)
        else:
             multiple_num = multiple_num * int(angka_num)
    elif angka_num == "STOP":
        print(f"Sum nilai ganjl: {sum_num}")
        print(f"Perkalian nilai genap: {multiple_num}")
        break
    
    
        
    
        


    