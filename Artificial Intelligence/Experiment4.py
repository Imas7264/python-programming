graph1 = {
 'A': ['B', 'G', 'D'],
 'B': ['A', 'E', 'F'],
 'C': ['F'],
 'D': ['A'],
 'E': ['B', 'G'],
 'F': ['B', 'C'],
 'G': ['A', 'E']
}

def DFS(graph, source):
 stack = [source]
 visited = set()
 path = []
 while len(stack)>0:
  if stack[-1] not in visited:
   visited.add(stack[-1])
   path.append(stack[-1])
   for i in graph[stack[-1]]:
    stack.append(i)
  else:
   stack.pop()

 print('DFS Sequence: ', path)

DFS(graph1, 'D')