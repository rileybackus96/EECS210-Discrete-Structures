# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 06
# Description: To find the next permutation in lexicographic order.
# Collaborators: None

def next_permutation(list):
    j = len(list) - 2                                                               #this looks at the 2nd to last number in the list
    while list[j] >= list[j + 1]:                                                   #compares that the left number is larger than the right digit (when reading going down in value)
        j -= 1                                                                      #continues this loop until it finds a number to the left that is smaller
    
    k = len(list) - 1                                                               #looks at the last number in the list
    while list[j] >= list[k]:                                                       #goes to find the next largest digit that isnt what j is
        k -= 1

    temp = list[j]                                                                  #this block of code switches j and k                              
    list[j] = list[k]
    list[k] = temp
    
    r = len(list) - 1                                                               #puts the list back in numerical order
    s = j + 1
    while r > s:
        temp = list[r]
        list[r] = list[s]
        list[s] = temp
        r -= 1
        s += 1
    return list

def main():
    number_list = []                                                                #initilizes the list
    num = str(input("Enter a number without duplicate numbers: "))                  #asks for a number
    for i in num:
        number_list.append(int(i))                                                  #puts the number into the list
    next = next_permutation(number_list)                                            #finds the next permutation
    print(*next, sep ='')                                                           #prints it looking fancy
    

main()