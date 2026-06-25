'''
Problem Statement

You are given a sorted array of integers of size N and a target value X.

Your task is to:

1. Find the first occurrence of X
2. Find the last occurrence of X
3. Find the difference between the last and first
occurrence

If the target element is not present in the array, print -1
The solution should be implemented by Binary Search

Input Format

-> First line contains an integer N - size of the array.
-> Second line contains N space-separated sorted integers.
-> Third line contains the target element X.

Output Format

Print:
FirstOccurrence LastOccurrence Difference
If the target is not found, print:-1

Example 1

Input:
8
1 2 2 2 3 4 5 5
2

Output:
1 3 2

'''

def solve(N,arr,X):
    first_occ = -1
    last_occ=-1
    l=0
    r=N - 1
    while(l<=r):
        mid = l + (r-l)//2
        if arr[mid] == X :
            first_occ = mid
            r=mid-1
        elif arr[mid] > X:
            r=mid-1
        else:
            l=mid+1
    l=0
    r=N - 1
    while(l<=r):
        mid = l + (r-l)//2
        if arr[mid] == X :
            last_occ = mid
            l=mid+1
        elif arr[mid] > X:
            r=mid-1
        else:
            l=mid+1
    if first_occ != -1 and last_occ != -1:
        print(f"{first_occ} {last_occ} {last_occ-first_occ}")
    else:
        print("-1")


if __name__ == "__main__":
    N=int(input())
    arr=[int(x) for x in input().split(" ")]
    X=int(input())
    solve(N,arr,X)