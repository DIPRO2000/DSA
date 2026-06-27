'''
Problem Statement

A society maintains a list of registered vendors who are allowed to enter the premises.

You are given:

-> A list of registered vendor IDs
-> A sequence of gate operations

The system must process the following operations:

Operations

1. ENTRY X

-> If vendor X is registered, allow entry and add the vendor to active vendor
-> Otherwise,count it as a Blocked attempt

2. CHECK X
-> Count the check request.

3. EXIT X
-> Remove vendor X from active vendors if present.

At the end, print:

-> Total Active Vendors
-> Total Blocked Attempts
-> Total Checked Requests

Input Format

-> First line contains an integer N - number of registered vendors.
-> Second line contains N space-separated vendor IDs.
-> Third line contains an integer M - number of operations.
-> Next M lines contain operations.

Output Format

Print:
Active Vendors: X
Blocked: Y
Checked: Z

Where:
a)X = number of active vendors
b)Y = number of blocked attempts
c)Z = number of check requests

Input

2
101 102
5
ENTRY 101
ENTRY 102
ENTRY 103
CHECK 105
EXIT 101

Output

Active Vendors: 1
Blocked: 1
Checked: 1
'''

N=int(input())
v_id=[int(x) for x in input().split(" ")]
M=int(input())

active=set()
blocked=0
checked=0

for i in range(M):
    inp=input().split(" ")
    if inp[0] == "ENTRY":
        if int(inp[1]) in v_id:
            active.add(int(inp[1]))
        else:
            blocked+=1
    elif inp[0] == "CHECK":
        checked+=1
    else:
        active.remove(int(inp[1]))
print(f"Active Vendors: {len(active)}")
print(f"Blocked: {blocked}")
print(f"Checked: {checked}")