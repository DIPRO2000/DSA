
def solve(N,A):
    st=[i for i in range(1,N+1)]
    check=0
    count=0
    while(check == 0):
        temp=st[:]
        check=1
        for i in range(N):
            if(st[i] != A[i]):
                check=0
            temp[A[i]-1]=st[i]
        count+=1
        st=temp[:]
    print(f"{count}")

N=3
A=[1,2,3]
solve(N,A)