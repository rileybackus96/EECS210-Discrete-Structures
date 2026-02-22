# Name: Riley Backus
# KUID: 3139390
# LAB Session: Tuesday 8 a.m.
# LAB Assignment: 10
# Description: This program implements Dijkstra’s algorithm to find the shortest path between two vertices

#yea idfk what im doing

def pseudo_code(graph, start, end):
    L = []
    n = len(graph)
    vertices = [chr(ord('a') + i) for i in range(n)]    #this names the rows in the given matrix, i had no clue how to compare the start values to this is found code
    L = {i: float('inf') for i in vertices}
    previous = {i: None for i in vertices}
    L[start] = 0
    S = set()
    while end not in S:
        minimum = 99999
        for i in vertices:
            if i == "*":
                pass
            elif type(i) < minimum:
                minimum = i
        u = minimum
        S.add(u)
        u_index = vertices.index(u)
        for v_index in range(n):
            v = vertices[v_index]
            if v not in S and graph[u_index][v_index] != float("inf"):
                if L[u] + graph[u_index][v_index] < L[v]:
                    L[v] = L[u] + graph[u_index][v_index]
                    previous[v] = u


def main():
    user_input = []
    n = int(input("Enter the number of vertices in this graph: \n"))    #asks user for length of the matrix verticies
    for i in range(n):
        vert = input(f"Enter the matrix subset for the {i + 1} vertex (use * to represnt no path): ")   #asks user to input the connections for that vertex
        values = vert.split()   #splits and creates each value as an int
        for j in values:
            if j == '*':
                pass
            else:
                j = int(j)
        user_input.append(values)    #stores each vertex
    start = str(input("Enter the starting vertex: \n"))
    end = str(input("Enter the starting vertex: \n"))
    path, length = pseudo_code(user_input,start,end)


main()