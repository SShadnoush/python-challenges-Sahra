# sulotion 1:

input01 = 9

def is_aval (x):
    if x <= 1 :
        return False
    
    if x == 2:
        return True

    for i in range(2 , x):
        if x/i == int (x/i):
            return False
        
    return True

print(is_aval(input01))

# .-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-.

# sulotion 2:

# print("Please enter a number:")
# input01 = int(input())

# def is_aval (x):
#     if x < 1 :
#         return False
    
#     if x == 1:
#         return "na aval ast na morakab"  
    
#     if x == 2:
#         return True

#     for i in range(2 , x):
#         if x/i == int (x/i):
#             return "aval nist"
        
#     return True

# print(is_aval(input01))





