
S=input()
N=len(S)

seen=set()
for i in range(N):
    sub=""
    for j in range(i,N):
        ele=S[j]
        sub+=ele
        seen.add(sub)
substring=list(seen)


def merge(l,r):
    i=0
    j=



def merge_sort(s):
    l=len(s)
    mid = l // 2
    left=s[:mid]
    righ=s[mid+1:]
    left_str=merge_sort(left)
    right_str=merge_sort(righ)
    return merge(left_str,right_str)
