# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 01
# Description: This program takes two bitstrings of length n and utilizes 3
# functions to output the calculations of bitwise AND, OR, and XOR.
AND = []
OR = []
XOR = []

def main():
    bit1 = str(input(f"Enter The First Binary Number: "))
    bit2 = str(input(f"Enter The Second Binary Number: "))
    if(len(bit1) != len(bit2)):
        print(f"The length of the two bits you entered are not the same")
        return
    if(len(bit1) > 12 or len(bit1) < 0):
        print(f"The bits you gave were not in the proper range")
        return
    currentlength = 0
    for i in bit1:
        while(currentlength <= len(bit1) - 1):
            if bit1[currentlength] == "0":
                if bit2[currentlength] == '0':
                    AND.append("0")
                    OR.append("0")
                    XOR.append("0")
                elif bit2[currentlength] == '1':
                    AND.append("0")
                    OR.append("1")
                    XOR.append("1")

            if bit1[currentlength] == '1':
                if bit2[currentlength] == '0':
                    AND.append("0")
                    OR.append("1")
                    XOR.append("1")
                elif bit2[currentlength] == '1':
                    AND.append("1")
                    OR.append("1")
                    XOR.append("0")
            currentlength = currentlength +1
    print("And Function: ",*AND)
    print("Or Function: ",*OR)
    print("XOR Function: ",*XOR)

main()