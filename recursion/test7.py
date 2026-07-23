'''
Jump Game-II
Given an array give the minimum number of steps required to reach the end of the array.
Example:
Input:
8
2 3 1 4 1 1 1 2

Output:
3

Description:
Starting from ind 0,we can take max 2 steps so we go to either 3 or 1 then from 3 or 1 we go to 4 tthen we can reach the end.
Thus both paths gives minimum,
2->3->4->2
2->1->4->2
'''
import sys

N=int(input())
arr=[int(x) for x in sys.stdin.readline().split()]

def jumping(ind,jump):
    if ind == N-1:
        return jump
    
    mn_steps=float('inf')
    
    for i in range(ind+1, min(N, ind+1+arr[ind])):

        steps = jumping(i, jump + 1)

        mn_steps=min(mn_steps, steps)
    
    return mn_steps


print(jumping(0,0))