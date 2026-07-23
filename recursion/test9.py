'''
N-Queens Problem
'''

N=int(input())

board = [['.']*N for _ in range(N)]

ans=[]

def queen(row):
    if row == N:
        ans.append(["".join(r) for r in board])
        return

    for i in range(N):
        if (isSafe(row,i)):
            board[row][i]='Q'
            queen(row+1)
            board[row][i]='.'

def isSafe(row,col):
    for i in range(row):
        if board[i][col] == 'Q':
            return False

    i=1
    while row-i>=0 and col-i>=0:
        if board[row-i][col-i] == 'Q':
            return False
        i+=1

    i=1
    j=1
    while row-i>=0 and col+j<N:
        if board[row-i][col+j] == 'Q':
            return False
        i+=1
        j+=1
    return True

queen(0)
print(ans)