# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 09
# Description: This program is given an undirected graph and determines if the user given input is connected or not

def checking_if_connected(graph):   #a function that tries and finds if theyre all connected
    n = len(graph)  #gets the same length as before
    visited = []    #this is kinda like a checklist for later to make sure we have made it everywhere
    visit_que = [0] #this is a queue function, which starts at the first vertex and its connections
    while len(visit_que) != 0:  #as long as there is something in the queue
        current = visit_que.pop(0)  #looks at whats first and removes it from the queue
        if current not in visited:  #looks to see if i already have it in the check list
            visited.append(current) #adds it
            for vertex in range(len(graph[current])): #a nested loop that looks at each connection 
                if graph[current][vertex] == 1 and vertex not in visited:   #finds a connection that isnt already in the visted checklist
                    visit_que.append(vertex) #it adds that to the queue
    if len(visited) == n: # once the queue is completely empty it checks with the checklist that everything was accounted for
        return True # returns true if it was
    else:
        return False    # returns false if not


def main():
    graph = []  #2-D list that holds each vertex's connections
    n = int(input("Enter the number of vertices in this graph: \n"))    #asks user for length of the matrix verticies
    for i in range(n):
        vert = input(f"Enter the matrix subset for the {i + 1} vertex: ")   #asks user to input the connections for that vertex
        values = list(map(int, vert.split()))   #splits and creates each value as an int
        graph.append(values)    #stores each vertex
    #print(graph)
    if checking_if_connected(graph):    #calls a function to see if it returns true or false
        print(f"This graph is connected")   #prints if true
    else:
        print(f"This graph is not connected")   #prints if false

main()