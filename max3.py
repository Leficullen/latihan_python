i = int(input("Enter integer i: "))
j = int(input("Enter integer j: "))
k = int(input("Enter integer k: "))

if (i > j > k) or (i > k > j) or (i > j == k):
    hasil = "i"
elif (j > i > k) or (j > k > i) or (j > i == k):
    hasil = "j"
elif (k > j > k) or (k > j > i) or (k > i == j):
    hasil = "k"
else:
    hasil = "tidak ada"

print(f"Integer terbesar adalah: {hasil}")


