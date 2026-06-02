graph1 = {
 'A': [('B', 1), ('C', 4)],
 'B': [('A', 1), ('C', 2), ('D', 5)],
 'C': [('A', 4), ('B', 2), ('D', 1)],
 'D': [('B', 5), ('C', 1), ('E', 3)],
 'E': [('D', 3)]
}

heuristic = {
 'A': 7,
 'B': 6,
 'C': 5,
 'D': 4,
 'E': 0
}

import heapq

def astar(s, g, h, graph):
 parent = {s: None}

 gc = {node: float('inf') for node in graph}
 gc[s] = 0

 fc = {node: float('inf') for node in graph}
 fc[s] = h[s]

 ol = []
 heapq.heappush(ol, (fc[s], s))

 while ol:
  cf, c = heapq.heappop(ol)

  if c == g:
   path = []
   while c is not None:
    path.append(c)
    c = parent[c]
   return path[::-1]
  
  for n, w in graph[c] :
   temp = gc[c] + w

   if temp < gc[n]:
    parent[n] = c
    gc[n] = temp
    fc[n] = temp + h[n]
    heapq.heappush(ol, (fc[n], n))
 
 return None

start = 'A'
goal = 'E'

path = astar(start, goal, heuristic, graph1)
print(path)