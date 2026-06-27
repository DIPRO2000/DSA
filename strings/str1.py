A = "abcab"
B = "aabab"


def solve(A,B):
    n=len(A)
    for i in range(n):
        if A[i] < B[i]:
            print("-1")
            return
    
    A=list(A)
    moves=0
    
    for i in range(ord('a'),ord('z')+1):
        c=chr(i)

        indices=[i for i in range(n) if A[i]!=B[i] and B[i]==c]

        if indices:
            smallest=min([A[i] for i in indices])

            if smallest > c:
                print("-1")
                return
            
            for i in indices:
                A[i]=c
            moves+=1

solve(A,B)