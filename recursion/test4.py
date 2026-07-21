'''
Given a collection of candidate numbers ( candidates ) and a target number ( target ), find all unique combinations in candidates where the candidate numbers sum to
target .

Each number in candidates may only be used once in the combination.

Note: The solution set must not contain duplicate combinations.

Example 1:

Input: candidates = [10,1,2,7,6,1,5], target = 8
Output:
[
[1,1,6],
[1,2,5],
[1,7],
[2,6]
]
'''
arr=[int(x) for x in input().split(" ")]
K=int(input())
l=len(arr)

arr=sorted(arr)

ans=[]

def combSum(ind,t,s):
    if s == K:
        ans.append(t[:])
        return
    
    for i in range(ind,l):
        if s + arr[i] > K:
            break
        if arr[i] == arr[i-1] and i >0:
            continue

        t.append(arr[i])
        combSum(i+1,t,s+arr[i])
        t.pop()

combSum(0,[],0)
print(ans)