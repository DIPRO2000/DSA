'''
Print a sub sequences of an array.
Eg:[1,2,3]:  Output:[] [1] [1,2] [1,3] [1,2,3] [2] [2,3] [3]
'''

N=[int(x) for x in input().split(" ")]

subsequence=set()
temp=[]
l=len(N)

def sub(i,t):
    if i>=l:
        print(t,end=" ")
        return
    t.append(N[i])
    sub(i+1,t)
    t.pop()
    sub(i+1,t)



sub(0,temp)