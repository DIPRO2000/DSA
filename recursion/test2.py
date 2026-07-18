'''
Sum of sequence in array equals to K
'''

N=[int(x) for x in input().split(" ")]
S=int(input())

temp=[]
l=len(N)


def sub(i,t,s):
    if s == S:
        print(t)
        return
    if i>=l:
        return
    t.append(N[i])
    sub(i+1, t, s+N[i])
    t.pop()
    sub(i+1, t, s)



sub(0,temp,0)