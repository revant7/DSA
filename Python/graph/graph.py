class Graph:
    def __init__(self, V):
        self.V = V 
        self.L = [[] for i in range(V)]
        
    def addEdge(self, a, b):
        self.L[a].append(b)
        self.L[b].append(a)
        
    def printList(self):
        for i in range(self.V):
            print(f"{i}: {self.L[i]}")
    

g = Graph(5)
g.addEdge(0, 1)
g.addEdge(1, 2)
g.addEdge(1, 3)
# g.addEdge(2, 3)
g.addEdge(2, 4)
g.printList()
from bfs import bfs
bfs(g)
print()
from dfs import dfs

dfs(g)

