def fibonacci(n):
    if (dp[n]!=-1):
        return dp[n]
    dp[n]=fibonacci(n-1) + fibonacci(n-2)
    return dp[n]

N=int(input())
dp=[-1]*(N+1)
dp[0]=0
dp[1]=1
ans=fibonacci(N-1)
print(f"Answer:{ans}")
print(dp)