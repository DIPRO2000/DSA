def rotLeft(N,K,arr):
    K=K%N
    for i in range(K):
        t=arr.pop(0)
        arr.append(t)
    print(" ".join(map(str, arr)))
    return

if __name__ == "__main__":
    inp1=input().split(" ")
    N=int(inp1[0])
    K=int(inp1[1])
    arr=[int(i) for i in input().split(" ")]
    rotLeft(N,K,arr)
