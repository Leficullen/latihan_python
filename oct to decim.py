def oct_to_decimal(oct):
    # TODO
    
    oct_digit = len(str(oct))
    powers_init = oct_digit - 1
    sum_result = 0
    
    for i in (oct_digit, 0, -1):
        for char in str(oct):
            sum_result += oct * 8 ** oct_digit - 1
            powers_init -= 1 

    return sum_result
oct_to_decimal(257)

            
            
        
        