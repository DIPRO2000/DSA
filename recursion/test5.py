'''
Given a list(Arr) of N integers, print sums of all subsets in it. Output should be printed in increasing order of sums.
Example 1:

Input:
N = 2
Arr = [2, 3]
Output:
0 2 3 5
Explanation:
When no elements is taken then Sum = 0.
When only 2 is taken then Sum = 2.
When only 3 is taken then Sum = 3.
When element 2 and 3 are taken then
Sum = 2+3 = 5.
'''
arr=[int(x) for x in input().split(" ")]
ans=[]
l=len(arr)

def subsetSum(ind,s):
    if ind == l:
        ans.append(s)
        return
    
    subsetSum(ind+1,s+arr[ind])

    subsetSum(ind+1,s)

subsetSum(0,0)
print(sorted(ans))