def ChkPrime(Num):
    if Num <= 1:
        return False 
    
    divisior = 2
    while divisior * divisior <= Num:
        if Num % divisior == 0:
            return False
        divisior += 1
    return True
    