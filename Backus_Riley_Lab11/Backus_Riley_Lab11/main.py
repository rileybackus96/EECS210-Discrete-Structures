# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 11
# Description: This program converts arithmetic expression in prefix form to postfix form.

#function that changes the userinput
def switch(user_input):
    #what will be printed later
    result = []
    #we want the reversed since postfix proccesses the math operators right to left
    reversed_user_input = reversed(user_input)
    #a set that shows all the math operations we can handle
    symbols = {"*", "/", "^", "+", "-"}
    for i in reversed_user_input:
        #if we hit a math operator, it combines them to form a new string that takes the num/letters and puts them in front of the math operator
        if i in symbols:
            symbol1 = result.pop()
            symbol2 = result.pop()
            merge = f"{symbol1} {symbol2} {i}"
            result.append(merge)
        #if there was no operator seen, it will just append the value
        else:
            result.append(i)
    #this loop creates a single string as an output, which is sent back to main to be printed
    return result[0]



def main():
    #gets the input from user
    userstr = str(input("Enter the prefix expression using spaces: \n")).strip()
    #creates a string variable that is both split and striped
    user_input = userstr.split()
    #calls the funciton to switch from prefix to postfix
    result = switch(user_input)
    #prints it nicer than example :)
    print(f"The output is: {result}")
main()
