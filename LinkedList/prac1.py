'''
Problem Statement: Given the head of a linked list of integers, determine the middle node of the linked list. However, if the linked list has an even number of nodes, return the second middle node.

Examples
Example 1:
Input:
 LL: 1  2  3  4  5
'''

class LL:
    def __init__(self,val,next=None):
        self.val=val
        self.next=next

N=input().split(" ")

dummy=LL(0)
temp=dummy
for a in N:
    node=LL(int(a))
    temp.next=node
    temp=temp.next