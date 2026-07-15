class LL:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next

Head=LL(1)
pt1=LL(3)
pt2=LL(5)
Head.next=pt1
pt1.next=pt2
t=pt1.next
pt1.next=Head
Head.next=t

Head=pt1

temp=Head
while temp is not None:
    print(temp.val,end="")
    temp=temp.next
    print(" -> ",end="")

