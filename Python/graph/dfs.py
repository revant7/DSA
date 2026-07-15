# def dfs(graph):
#     stack = []
#     visited = [False for i in range(graph.V)]
    
#     stack.append(0)
#     visited[0] = True
    
#     while len(stack) > 0:
#         src = stack.pop()
#         print(src)
#         for i in graph.L[src]:
#             if visited[i] == False:
#                 visited[i] = True
#                 stack.append(i)
                
    
# def dfsHelper(src, visited, L):
#     print(src)
#     visited[src] = True
#     for i in L[src]:
#         if visited[i] == False:
#             dfsHelper(i,visited, L)
            
# def dfs(graph):
#     src = 0
#     visited = [False for i in range(graph.V)]
#     L = graph.L 
#     dfsHelper(src, visited, L)
    

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}

def dfs(node):
    print(node)
    vis[ord(node)-ord("A")] = True
    for i in graph[node]:
        if not vis[ord(i)-ord("A")]:
            dfs(i)

vis = [False for i in range(6)]
dfs("A")
