# farz = Qotr asli : index(satr) = index(sotun)
# sulotion 1:
input01 = [
    [9 ,8 ,7],
    [6 ,5 ,4],
    [3 ,2 ,1] ]

def sum_mainDiameter (matrix):
    theSum = 0

    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if i == j :
                theSum += matrix[i][j]
    return theSum

print(sum_mainDiameter(input01))


# .-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-.-.-.
# sulotion 2

# input01 = [
#     [9 , 8 , 7],
#     [6 , 5 , 4],
#     [3 , 2 , 1] ]

# def sum_mainDiameter (matrix):
#     x = sum(matrix[i][i] for i in range(len(matrix)))
#     return x

# print(sum_mainDiameter(input01))



