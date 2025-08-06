# sulotion 1:

int_list = [4 ,3 ,3 ,3 ,2 ,2 ,1]

def most_frequent_item(list):
    memory = {}

    for num in list:
        if num in memory:
            memory[num] += 1
        else:
            memory[num] = 1 
    
    most_count = 0
    most_freq = None

    for num , count  in memory.items():
        if count > most_count:
            most_count = count
            most_freq = num
        
    return most_freq

print(most_frequent_item(int_list))

# .-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-.

# sulotion 2:

# print("Enter numbers separated by space: ")
# int_list = list(map(int, input().split()))

# def most_frequent_item(list):
#     memory = {}

#     for num in list:
#         if num in memory:
#             memory[num] += 1
#         else:
#             memory[num] = 1 
    
#     most_count = 0
#     most_freq = None

#     for num , count  in memory.items():
#         if count > most_count:
#             most_count = count
#             most_freq = num
        
#     return most_freq

# print( "most frequent number is:",most_frequent_item(int_list))

    




