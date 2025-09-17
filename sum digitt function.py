def sumdigit(angka):
    d3 = angka % 10
    d2 = (angka//10) % 10
    d1 = (angka//100)
    print(d1+d2+d3)
sumdigit(123)