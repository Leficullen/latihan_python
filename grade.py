nilai = int(input("Nilai : "))

while nilai >= 0 and nilai <= 100:
    if nilai >= 90:
        grade = "A"
    elif 90 > nilai >= 80:
        grade = "B"
    elif 80 > nilai >= 70:
        grade = "C"
    elif 70 > nilai >= 60:
        grade = "D"
    else:
        grade = "E"
    break

print(f"Grade kamu adalah: {grade}")


    

