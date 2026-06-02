graph1 = {
 'A': ['B', 'G', 'D'],
 'B': ['A', 'E', 'F'],
 'C': ['F'],
 'D': ['A'],
 'E': ['B', 'G'],
 'F': ['B', 'C'],
 'G': ['A', 'E']
}

def BFS(graph, source):
 queue = [source]
 visited = set()
 path = []
 while len(queue)>0:
  popped = queue.pop(0)

  if popped not in visited:
   visited.add(popped)
   for i in graph[popped]:
    queue.append(i)

   path.append(popped)

 print('BFS Sequence: ', path)

BFS(graph1, 'D')