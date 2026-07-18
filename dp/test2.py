'''

'''

N=int(input())
hs={(0,0):1}

def pairs(open,close):
    
    if (open,close) in hs:
        return hs[(open,close)]
    
    ways=0

    if open > 0:
        ways+=pairs(open-1,close)
    
    if close > open:
        ways+=pairs(open,close-1)
    
    hs[(open,close)] = ways
    return ways

print(pairs(N,N))
