'''

Problem Statement

You are given the student ID and corresponding score of N students.

You are also given:

a) X -> score to check
b) K > required frequency

Count how many times the score X appears.

-> If the frequency of X is greater than or equal to K, print the last student ID having score X.
-> Otherwise, print -1.

Input Format

-> First line contains Integer N
-> Next N values contain:

StudentID Score

-> Next line contains integer X
-> Last line contains integer K

Example Input

5
112 13
114 15
117 15
118 13
119 20
15
2

Explaination:
X=15 so Student Id 114 117
Frequency of 15=2    so 2>=K where K=2

Output(Last Student Id):
117
'''

def solve(arr,N,X,K):
    freq=0
    last_id=0
    for a in arr:
        if a[1] == X:
            freq+=1
            last_id=a[0]
    if freq >= K:
        print(last_id)
    else:
        print(-1)

if __name__ == "__main__":
    N=int(input())
    arr=[]
    for i in range(N):
        temp=input().split(" ")
        arr.append((int(temp[0]),int(temp[1])))
    X=int(input())
    K=int(input())
    solve(arr,N,X,K)