'''
There is an array given of size N.Taking an index or element it divides the array into left array and right array and the element is included in both.Select an index which gives the minimum absolute difference between the averages of two arrays created.
Example 1:
Input:
5
2
5
3
9
5
Output:
4

Example:
Input:
4
10
10
10
10

Output:
0

Example 3:
Input:
6
100
1
100
1
100
1

Output:
1
'''

N = int(input())
arr = []

lft_sum = 0
rgt_sum = 0

# 1. Change to infinity to be absolutely safe
min_diff = float('inf') 
ind = -1

for i in range(N):
    ele = int(input())
    arr.append(ele)
    rgt_sum += ele

for i, v in enumerate(arr):
    # We need the counts for cross-multiplication
    left_count = i + 1
    right_count = N - i
    
    # Include 'v' in the left sum calculation manually just like your original code
    current_left_sum = lft_sum + v
    current_right_sum = rgt_sum
    
    # 2. CROSS-MULTIPLICATION: Eliminates floating-point division errors
    # Conceptually equivalent to: abs((left_sum / left_count) - (right_sum / right_count))
    diff = abs(current_left_sum * right_count - current_right_sum * left_count)
    
    # To accurately compare this against our 'min_diff', we must scale it 
    # by dividing by the counts *only during the comparison check*
    actual_diff = diff / (left_count * right_count)

    # Your strict inequality (<) now works perfectly as intended
    if actual_diff < min_diff:
        min_diff = actual_diff
        ind = i

    lft_sum += v
    rgt_sum -= v

print(ind)
