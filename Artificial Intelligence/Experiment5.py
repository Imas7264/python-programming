import sys
import numpy as np

n = int(input("Enter N: "))
if(n<4):
 print("Invalid N")
 sys.exit()

mat = np.zeros((n, n), dtype="i")
print(mat)

def NQ(i, mat):
 if i == n:
  for k in range(0, n):
   for l in range(0, n):
    if mat[k][l] == -1:
     mat[k][l] = 0
  print(mat)
  # return
  sys.exit()

 for j in range(0, n):
  if mat[i][j] == 0:
   Cmat=mat.copy()
   mat[i][j]=i+1
   setD(i, j, mat)
   NQ(i+1, mat)
   mat=Cmat.copy()

def setD(i, j, mat):
 for e in range(0, n):
  if mat[i][e] == 0:
   mat[i][e]=-1

 for e in range(0, n):
  if mat[e][j] == 0:
   mat[e][j]=-1

 k, l = i-1, j-1
 while(k>-1 and l>-1):
  mat[k][l]=-1
  k, l = k-1, l-1

 k, l = i+1, j+1
 while(k<n and l<n):
  mat[k][l]=-1
  k, l = k+1, l+1

 k, l = i-1, j+1
 while(k>-1 and l<n):
  mat[k][l]=-1
  k, l = k-1, l+1

 k, l = i+1, j-1
 while(k<n and l>-1):
  mat[k][l]=-1
  k, l = k+1, l-1


NQ(0, mat)