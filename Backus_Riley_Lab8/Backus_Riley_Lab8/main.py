# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 08
# Description: This program computes transitive closure using the Warshall's method

#seperate function to replicate the pseudo-code
def Warshall(M):     #M is given as a list which is provided by user in main
    n = len(M)     #gets the length of the function
    W = M.copy()   #pseduo-code
    for i in range(n):   #pseduo-code but i changed the variable names around cause it makes more sence
        for j in range(n):   #pseduo-code
            for k in range(n):   #pseduo-code
                W[j][k] = W[j][k] or (W[j][i] and W[i][k])   #pseduo-code
    return W   #pseduo-code

def main():  #main
    inputlist = []
    n = int(input(f"How many rows are in this matrix?:"))  #asks user for how many rows are in the list
    for i in range(n):  #runs the code that many times
        row = list(map(int, input(f"Enter row: ").split())) #makes sure that everything is being added to the list as an int
        inputlist.append(row)   #appends obviously

    result = Warshall(inputlist)     #calls the pseudo-code function
    for row in result:              #prints the return pretty
        print(row)
main()