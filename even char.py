word_string = str(input("Masukkan input: "))
for i in word_string:
    if i % 2:
        print(word_string[i])
        i += 1  
