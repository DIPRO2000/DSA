def solve(N,D):
    c=0
    no=D[0]
    for i in range(1,N):
        if D[i] != no:
            c+=1
    print(c)

N=3
D=[4,4,4]
solve(N,D)