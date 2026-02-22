# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 02
# Description: This program determines if a mapping is a function, one-to-one, and
# is onto, from the sets: {0,1,2,3} and {A,B,C,D}
usable_input = {'0','1','2','3'}
usable_output = {'A','B','C','D'}

def main():
    inputlist = []
    outputlist = []
    isonetoone = 0
    isonto = 0
    
    user_input = str(input("Enter Function Pairs: "))
    for character in user_input:
        if character == '0' or character == '1' or character == '2' or character == '3':
            inputlist.append(character)
        if character == 'A' or character == 'B' or character == 'C' or character == 'D':
            outputlist.append(character)
    #checks if the input is a function
    for digit in inputlist:
        curdigit = inputlist[int(digit)-1]
        if int(digit) != len(inputlist):
            for otherchars in range(len(inputlist)):
                if inputlist[int(digit)] == curdigit:
                    print("This is not a Function!")
                    return
    #checks if the input is one-to-one
    for letter in range(len(outputlist)):
        curlet = outputlist[int(letter)-1]
        if int(letter) != len(outputlist):
            for otherchars in range(len(outputlist)):
                if outputlist[int(letter)] == curlet:
                    isonetoone +=1
    if len(inputlist) == 1:
        isonetoone = 0
    #checks if the input is onto
    checklist = ["A","B","C","D"]
    for i in outputlist:
        for letter in checklist:
            if i == letter:
                checklist.remove(letter)
    if len(checklist) != 0:
        isonto += 1

    if isonetoone != 0 and isonto != 0:
        print("Function, Not One-To-One, Not Onto")
        return
    if isonetoone == 0 and isonto != 0:
        print("Function, One-To-One, Not Onto")
        return
    if isonetoone != 0 and isonto == 0:
        print("Function, Not One-To-One, Onto")
        return
    if isonetoone == 0 and isonto == 0:
        print("Function, One-To-One, Onto")
        return
main()
