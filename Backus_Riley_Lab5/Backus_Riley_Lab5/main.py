# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 05
# Description: Combines 2 sorted lists into 1 combined sorted list in O(n log(n))
# Collaborators: None

def merge(list1, list2):                                                            #function that takes the 2 lists given from user as input
    combined_list = []                                                              #initiializes the final list we want
    while len(list1) > 0 and len(list2) > 0:                                        #while there are things to look at function
        if list1[0] == list2[0]:                                                    #prevents duplicate numbers in the list
            combined_list.append(list1[0])
            list1.pop(0)
            list2.pop(0)
        elif list1[0] > list2[0]:                                                   #looks to see if the list 1 value is larger so it adds the other value first
            combined_list.append(list2[0])
            list2.pop(0)
        elif list1[0] < list2[0]:                                                   #same but for list 2
            combined_list.append(list1[0])
            list1.pop(0)
        if len(list1) == 0:                                                         #checks if the list 1 is empty to know to just dump the rest of the other list values in the combined list
            for num in list2:
                combined_list.append(num)
        elif len(list2) == 0:                                                       #same but for list 2
            for num in list1:
                combined_list.append(num)
    return combined_list                                                            #returns the final list with all the numbers in order

def main():
    list1 = []                                                                      #initializes both lists
    list2 = []
    userinput1 = str(input("Enter sorted list values for the first list:\n"))       #asks for user input for list 1
    values1 = userinput1.split()   
    for nums in values1:
        list1.append(int(nums))                                                     #adds user data to a list
    userinput2 = str(input("Enter sorted list values for the second list:\n"))      #gets 2nd list
    values2 = userinput2.split()
    for nums in values2:
        list2.append(int(nums))
    combined = merge(list1,list2)                                                   #runs a function to merge the sorted lists given by user
    print("")                                                                       #makes it look more pretty for the final combined list output
    print(*combined, sep =', ')                                                     #prints the combined list

main()