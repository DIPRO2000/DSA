'''
Given an integer array nums that may contain duplicates, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.

Example 1:

Input: nums = [1,2,2]
Output: [[], [1], [1,2), [1,2,2], [2], [2,2]]

Example 2:

Input: nums = [0]
Output: [[], [0]]

Constraints:

a) 1 <= nums.length <= 10
b) -10 <= nums[i] <= 10
'''

import sys
N=int(input())
arr=[int(x) for x in sys.stdin.readline().split()]

ans=[]

def subset(ind,t):
    
    ans.append(t[:])

    for i in range(ind,N):

        if i>0 and arr[i] == arr[i-1]:
            continue 
        
        t.append(arr[i])
        
        
        subset(i+1,t)
        t.pop()


subset(0,[])

print(ans)