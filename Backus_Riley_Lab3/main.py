# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 03
# Description: This program multiplies 2 matricies that only have 1's and 0's

def main():

    #i have no clue how to read in the input to the matrix other than like this
    
    rowsA = int(input("Enter the number of rows in matrix A: "))
    colA = int(input("Enter the number of columns in matrix A: ")) #Has to be the same as the rows in B
    colB = int(input("Enter the number of columns in matrix B: "))

    A = [[0 for _ in range(colA)] for _ in range(rowsA)]
    B = [[0 for _ in range(colB)] for _ in range(colA)]
    Final = [[0 for _ in range(colB)] for _ in range(rowsA)]

    for i in range(rowsA):
        row = input("Enter the row for A\n").split()
        for j in range(colA):
            A[i][j] = row[j]  
    
    for i in range(colA):
        row = input("Enter the row for B\n").split()
        for j in range(colB):
            B[i][j] = row[j] 

    for i in range(rowsA): 
        for j in range(colB):  
            for k in range(colA): 
                Final[i][j] |= int(A[i][k]) & int(B[k][j]) 

    for i in range(rowsA):
        for j in range(colB):
            if Final[i][j] >= 1:
                Final[i][j] = 1

    for row in Final:
        print(row)


main()