'''
Easy : Food Stamps
You want to buy food from a store. You have a scoring system that uses a unit called taste points.
Each time you buy a type of food, you can measure its tastiness by the number of taste points you get
from that food.
You have N types of food. You can buy any type any number of times, as long as the total number of
meals does not exceed M.
However, you don't want to grow tired of a food if you buy it too often. Therefore, you will get v[i] − d[i] ×
(ti − 1) taste points when you buy the i-th type of food for the ti-th time.
Find the maximum number of taste points you can achieve.
Input Format
The first line contains an integer, n, denoting the number of types of food you can buy.
The next line contains an integer, m, denoting the maximum number of meals you can buy.
Each line i of the n subsequent lines (where 0 ≤ i < n) contains an integer describing v[i].
Each line i of the n subsequent lines (where 0 ≤ i < n) contains an integer describing d[i].
Constraints
1 <= n <= 10^5
1 <= m <= 10^9
1 <= v[i] <= 10^9
1 <= d[i] <= 10^9
Sample Test Cases
Case 1
Input:
1
1
5
2
Output:
5
Explanation:
You can only buy the first food once and get 5 taste points.
Case 2
Input:
2
2
5
7
2
4
Output:
12
Explanation:
You can buy 1 meal of the first type and 1 meal of the second type of food. The answer therefore will be
5+7 = 12
Case 3
Input:
3
5
5
7
9
2
4
6
Output:
27
Explanation:
you can buy the 2 meals of the first type and 2 meals of the second type and 1 meal of the third type and
get 27 taste points as follows:
first type: 5 + (5 - 2) * 1 = 8
second type: 7 + (7 - 4) * 1 = 10
third type: 9 = 9
answer: 8 + 10 + 9 = 27

'''

n=int(input())
m=int(input())
v=[]
d=[]


def push(x):
    v.append(x)
    i=len(v) - 1

    while i > 0:
        p=(i-1)//2

        if v[p][0] >= v[i][0]:
            break

        v[p], v[i] = v[i], v[p]
        i=p
    
def pop():
    if not v:
        return None
    
    mx = v[0]
    v[0] = v[-1]

    v.pop()

    i=0
    n=len(v)
    while i < n:
        l=2*i + 1
        r=2*i + 2
        largest = i

        if l < n and v[l][0] > v[largest][0]:
            largest = l

        if r < n and v[r][0] > v[largest][0]:
            largest = r
        
        if largest == i:
            break

        v[i], v[largest] = v[largest], v[i]
        i=largest

    return mx

for i in range(n):
    a=int(input())
    push([a,i])

for i in range(n):
    a=int(input())
    d.append(a)

s=0
for i in range(m):
    ans=pop()
    if ans is None:
        break

    s+=ans[0]
    ans[0] -= d[ans[1]]

    if ans[0] > 0:
        push(ans)

print(s)
