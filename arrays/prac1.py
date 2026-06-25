'''
Problem Statement

Given an array of match scores and an integer K, find the
scores with the highest frequencies.
Print the scores arranged in decreasing order of frequency
and return only the first K scores.

If two scores have the same frequency, the score that
appears first in the array should come first.

Input Format
-> First line contains the array elements separated by commas.
-> Second line contains the integer K.

Output Format
Print the Top K most frequent scores

Input
17,38,17,38,3,12,4,38
2

Output
38 17
'''

def solve(arr,K):
    ele={}
    first_ind={}
    lst=[]
    ans=""
    for ind,a in enumerate(arr):
        if a not in ele.keys():
            ele[a]=1
            first_ind[a]=ind
        else:
            ele[a]+=1
    for k,v in ele.items():
        lst.append((k,v,first_ind[k]))
    sort_arr=merge_sort(lst)
    for i in range(K):
        ans+=str(sort_arr[i][0]) + " "
    print(ans)

def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=arr[:mid]
    right=arr[mid:]
    left_arr=merge_sort(left)
    right_arr=merge_sort(right)
    return merge(left_arr,right_arr)

def merge(left,right):
    new=[]
    i=0
    j=0

    while i < len(left) and j < len(right):
        if left[i][1] > right[j][1]:
            new.append(left[i])
            i+=1
        elif left[i][1] < right[j][1]:
            new.append(right[j])
            j+=1
        else:
            if left[i][2] < right[j][2]:
                new.append(left[i])
                i+=1
            else:
                new.append(right[j])
                j+=1
    
    new.extend(left[i:])
    new.extend(right[j:])
    return new


if __name__ == '__main__':
    inp = input()
    K= int(input())
    arr=[int(x) for x in inp.split(",")]
    solve(arr,K)
