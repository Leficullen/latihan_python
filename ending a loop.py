sum_result = 0

while True:
    n = input('Masukkan Angka ("Q" untuk berhenti): ')
    if n != "Q":
        sum_result += float(n)
    else:
        if sum_result == 0:
            print("No Data")
        else:
            print(f"Sum = {sum_result}")
        break