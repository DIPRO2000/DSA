
def sliding(K,GC):
    lf_pt=0
    rg_pt=0
    s=0
    while(s!=K):
        if(s<K):
            s+=GC[rg_pt]
            rg_pt+=1
        else:
            s-=GC[lf_pt]
            lf_pt+=1
    print(f"{lf_pt+1} {rg_pt}")
    return


N=10
K=15
GC=[5, 3, 7, 14, 18, 1, 18, 4, 8, 3]
sliding(K,GC)