# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 07
# Description: This program computes transitive closure.

import numpy   #yea idk how you want us to follow the psuedo-code to match with the big O without numpy  

#seperate function to replicate the pseudo-code
def closure(M):     #M is given as a list which is provided by user in main
    n = len(M)   #pseudo-code
    A = M     #pseudo-code
    B = A.copy()  #pseudo-code
    for i in range(n-1):  #pseudo-code
        A = numpy.matmul(A, B)  #the easiest way I found to try and keep it in the same O notation without my sub optimal for loops
        B = numpy.where((B + A) > 0, 1, 0)  #Adds the multiplied matrix to the orginal matrix, and then checks if its greater than 0, if so the value is set to one
    return B   #pseudo-code

def main():  #main
    inputlist = []
    n = int(input(f"How many rows are in this matrix?:"))  #asks user for how many rows are in the list
    for i in range(n):  #runs the code that many times
        row = list(map(int, input(f"Enter row: ").split())) #makes sure that everything is being added to the list as an int
        inputlist.append(row)   #appends obviously

    result = closure(inputlist)     #calls the pseudo-code function
    for row in result:              #prints the return pretty
        print(row)
main()