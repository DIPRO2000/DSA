'''
Given an array of N integers find all the permutations of that array and answer can be given in any order
Example:
Input:
1 2 3

Output:
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
'''

import sys
arr=[int(x) for x in sys.stdin.readline().split()]

N=len(arr)
ans=[]

#Approach I-using seen array
def permutationI(arr,t,seen):
    if len(t) == N:
        ans.append(t[:])
        return

    for i,v in enumerate(arr):
        if seen[i] == 1:
            continue

        seen[i]=1
        t.append(v)
        permutationI(arr,t,seen)
        seen[i]=0
        t.pop()

# Approach II:using swapping mechanism for permutation
def permutationII(arr,ind):
    if ind == N:
        ans.append(arr[:])
        return
    
    for i in range(ind,N):

        arr[ind] , arr[i] = arr[i] , arr[ind]

        permutationII(arr,ind+1)

        arr[ind] , arr[i] = arr[i] , arr[ind]




# permutationI(arr,[],[0]*(N))

permutationII(arr,0)
print(ans)