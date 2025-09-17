
def camel_to_snake(var_name):
    # TODO
    result = ""
    for i in (var_name):
        if i.isupper():
            result += "_" + i.lower()
        else:
            result += i
    return result
    
print(camel_to_snake("alFi"))