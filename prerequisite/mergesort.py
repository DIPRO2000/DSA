def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left=arr[:mid]
    right=arr[mid:]
    left_arr=merge_sort(left)
    right_arr=merge_sort(right)
    return merge(left_arr,right_arr)

def merge(left_arr,right_arr):
    new=[]
    i=0
    j=0

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] >= right_arr[j]:
            new.append(left_arr[i])
            i+=1
        else:
            new.append(right_arr[j])
            j+=1
    
    new.extend(left_arr[i:])
    new.extend(right_arr[j:])
    return new

inp = input()
arr= [int(x) for x in inp.split(",")]
new_arr=merge_sort(arr)
print(arr)
print(new_arr)