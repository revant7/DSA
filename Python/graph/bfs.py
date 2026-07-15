from collections import deque
def bfs(graph):
    visited = [False for i in range(graph.V)]
    dq = deque(list())
    
    dq.append(0)
    visited[0] = True
            
    while len(dq) > 0:
        src = dq.popleft()
        print(src)
        for i in graph.L[src]:
            if visited[i]==False:
                dq.append(i)
                visited[i] = True
                
                


# from collections import deque

# def bfs(graph):
#     dq = deque(list())
#     visited = [False for i in range(graph.V)]
    
#     dq.append(0)
#     visited[0] = True
    
#     while len(dq) > 0:
#         src = dq.popleft()
#         print(src)
        
#         for i in graph.L[src]:
#             if visited[i] == False:
#                 visited[i] = True
#                 dq.append(i)
    