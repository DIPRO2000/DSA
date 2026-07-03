
N=5
K=105
price=[10,10,40,50,90]
vol=[10,20,20,50,150]
dp_mat=[0] * (K+1)

for i in range(N):
    for j in range(K,price[i]-1,-1):
        
        dp_mat[j]=max(dp_mat[j],dp_mat[j-price[i]] + vol[i])
print(dp_mat)

