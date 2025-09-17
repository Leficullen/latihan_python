n_num = int(input("N: "))
a_num = int(input("A: "))
b_num = int(input("B: "))
sum_num = 0

for i in range (1, n_num +1):
    if i % a_num == 0 or i % b_num == 0:
        sum_num = sum_num + i
    else:
       continue
print(sum_num)
    