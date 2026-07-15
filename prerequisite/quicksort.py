def partition(arr,low,high):
    p=arr[low]
    i=low+1
    j=high
    while True:
        while i<=j and arr[i] <= p:
            i+=1
        while i<=j and arr[j] >= p:
            j-=1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break
    arr[low], arr[j] = arr[j], arr[low]
    return j


def quicksort(num,low,high):
    if low<high:
        pivot=partition(num,low,high)
        quicksort(num,low,pivot-1)
        quicksort(num,pivot+1,high)

N=[9,8,7,6,5,4,3,2,1]
quicksort(N,0,len(N)-1)
print(N)
