# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 04
# Description: Optimal program that implements the algorithm for fast modular exponentiation 
# Collaborators: None

#This is the pseudocode with actual readable variable names
def mod_solver(base, power, modulus):
    result = 1
    new_power = base % modulus
    while power > 0:
        if power & 1:
            result = (result * new_power) % modulus
        new_power = (new_power * new_power) % modulus
        power >>= 1         #does the same thing as "K-1" in the code
    return result

def main():
    #Initializes the variables
    base = 0
    power = 0
    modulus = 0

    #gets user input to assign above variables
    userinput = str(input("Enter a base number, power, and modulus:\n"))
    values = userinput.split()
    base = int(values[0])
    power = int(values[1])
    modulus = int(values[2])

    #runs the "given" pseudocode
    result = mod_solver(base, power, modulus)
    print(result)


main()