game_tree = {
 'A': ['B', 'C'],
 'B': ['D', 'E'],
 'C': ['F', 'G'],
 'D': 3,  # Leaf: value 3
 'E': 5,  # Leaf: value 5
 'F': 6,  # Leaf: value 6
 'G': 9   # Leaf: value 9
}

import math

def minmax(n, mp, a, b, gt):
 if isinstance(gt[n], int):
  return gt[n]
 
 if mp:
  mE = -math.inf
  for node in gt[n]:
   eval = minmax(node, False, a, b, gt)
   mE = max(eval, mE)
   a = max(eval, mE)

   if b<=a:
    break

  return mE
 
 else:
  mE = math.inf
  for node in gt[n]:
   eval = minmax(node, True, a, b, gt)
   mE = min(eval, mE)
   b = min(eval, mE)

   if b<=a:
    break

  return mE
 
bestVal = minmax('A', False, -math.inf, math.inf, game_tree)
print(bestVal)