'''
1. EASY
You’re given an array A of n integers and q queries.
Each query can be one of the following two types:
• Type 1 Query: (1, l, r) - Replace A[i] with 
(i-l+1)*A[l] for each index i, where l <= i <= r.
• Type 2 Query: (2, l, r) - Calculate the sum of the 
elements in A from index l to index r.
Find the sum of answers to all type 2 queries. Since 
answer can be large, return it modulo 109+7.
Sample Input 1
7
1
4
5
1
6
7
8
5
1 1 6
1 1 5
2 5 5
2 3 4
2 3 3
Sample Output 1
60
Sample Output Description 1
Here, n = 7
A = [1, 4, 5, 1, 6, 7, 8]
q = 5
queries = [[1, 1, 6], [1, 1, 5], [2, 5, 5], [2, 3, 4], [2, 3, 3]]
for query 1 -> (1, 1, 6)
Applying the operation on subarray from index 1 to 
6, A becomes, A = [1, 4, 8, 12, 16, 20, 24]
for query 2 -> (1, 1, 5)
Applying the operation on subarray from index 1 to 
5, A becomes, A = [1, 4, 8, 12, 16, 20, 24]
for query 3 -> (2, 5, 5)
calculate sum of array from index 5 to 5 -> sum = A[5] = 20
for query 4 -> (2, 3, 4)
calculate sum of array from index 3 to 4 -> sum = 
A[3]+A[4] = 28
for query 5 -> (2, 3, 3)
calculate sum of array from index 3 to 3 -> sum = 
A[3] = 12
Hence, answer is 20+28+12 = 60
'''

N=int(input())
arr=[]
for i in range(N):
    arr.append(int(input()))
Q=int(input())
query=[]
for i in range(Q):
    a=[int(x) for x in input().split(" ")]
    query.append(a)

def q1(l,r):
    for i in range(l,r+1):
        arr[i] = (i-l+1)*arr[l]

def q2(l,r):
    return sum(arr[l:r+1])

s=0
for a in query:
    if a[0] == 1:
        q1(a[1],a[2])
    else:
        s+=q2(a[1],a[2])

print(s)  