'''
Problem Statement: Given a linked list and an integer value val, insert a new node with that value at the beginning (before the head) of the list and return the updated linked list.

Examples
Input: 0->1->2, val = 5 
Output: 5->0->1->2
Explanation: We need to insert the value 5 before the head of the given Linked List.

'''

class LL:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next

N=[int(x) for x in input().split("->")]
dummy=LL(0)
temp=dummy
for a in N:
    node=LL(a)
    temp.next = node
    temp=temp.next

head = dummy.next

V=int(input())

new_node=LL(V)
new_node.next = head
head=new_node

output_nodes = []
temp = head
while temp is not None:
    output_nodes.append(str(temp.val))
    temp = temp.next

print("->".join(output_nodes))

