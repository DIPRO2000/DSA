'''
Problem Statement

You are given 10 predefined ranks
arranged in ascending order:

1 2 3 4 5 6 7 8 9 10

You need to take an integer N as input.

-> If N is not in the range 1 to 10, print:Invalid Input

-> Otherwise:
Print the Nth smallest rank
Print the Nth largest rank

Both values should be printed on the same line separated by a space.

Input Format
-> A single integer N

Output Format
-> Print Invalid Input if N is not between 1 and 10.
-> Otherwise print:NthSmallest NthLargest

Constraints -> 1 <= N <= 10

Example 1
Input
3

Output
3 8

Explanation
Ranks are:

1 2 3 4 5 6 7 8 9 10

-> 3rd smallest = 3
-> 3rd largest = 8

So output is:
3 8
'''

N=int(input())
if (1 <= N <= 10):
    print(f"{N} {10-N+1}")
else:
    print("Invalid Input")