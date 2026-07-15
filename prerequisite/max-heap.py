heap=[]

def push(x):
    heap.append(x)
    i=len(heap)-1

    while i > 0:
        p=(i-1)//2
        if heap[p] >= heap[i]:
            break
        heap[p],heap[i] = heap[i], heap[p]
        i=p

def pop():
    if not heap:
        return None
    mx = heap[0]
    heap[0] = heap[-1]
    heap.pop()

    i=0
    n=len(heap)

    while True:
        l=2*i + 1
        r=2*i + 2
        largest = i

        if l < n and heap[l] > heap[largest]:
            largest = l

        if r < n and heap[r] > heap[largest]:
            largest = r
        
        if largest == i:
            break

        heap[i] , heap[largest] = heap[largest], heap[i]
        i=largest

    return mx

    
push(10)
push(4)
push(14)
push(7)
while heap:
    print(pop())