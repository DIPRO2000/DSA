'''
You are given N locks in a row (1-indexed). Each lock i has a value L[i]. There is also one key under each
lock, and key j has value L[j].
You may assign some keys to some locks under the following rules:
. You may assign key j to lock i only if: j < i. (Each key can only be used on a lock to its right.)
. Assignments where the key and lock have the same value are forbidden: L[j] ≠ L[i] (So the
effective value is never zero.)
. Assigning key j to lock i gives: E = |L[j] − L[i]|
. Each lock can be assigned at most once, and each key can be used at most once.
. Let even be the number of assignments with even effective value, and odd be the number of
assignments with odd effective value. A set of assignments is valid only if: even ≥ odd. This
condition applies to the nal chosen set.
. You must perform at least one assignment.
Find the minimum possible sum of effective values over all valid assignment sets. If no valid set exists,
output -1 .
Notes:
Arrays are 1-indexed.
Effective value can never be zero due to the rule L[j] ≠ L[i] .
Parity is evaluated after the entire assignment set is chosen.
Input Format
The rst line contains an integer, N, denoting the number of locks.
Each line i of the N subsequent lines (where 1 ≤ i <= N) contains an integer describing L[i].
Constraints
1 <= N <= 200
1 <= L[i] <= 10^5
Sample Test Cases
Case 1
Input:
6
 41
 54
 15
 4
 54
 4
Output:
26
Explanation:
Build allowed assignments (j < i and L[j] ≠ L[i]) and their costs
 List of candidate pairs (sorted increasing by cost):
 (3 → 4): |15 − 4| = 11 — odd
 (3 → 6): |15 − 4| = 11 — odd
 (1 → 2): |41 − 54| = 13 — odd
 (1 → 5): |41 − 54| = 13 — odd
 (1 → 3): |41 − 15| = 26 — even
 (1 → 4): |41 − 4| = 37 — odd
 (1 → 6): |41 − 4| = 37 — odd
 (2 → 3): |54 − 15| = 39 — odd
 (3 → 5): |15 − 54| = 39 — odd
 
(2 → 4): |54 − 4| = 50 — even
(2 → 6): |54 − 4| = 50 — even
 (4 → 5): |4 − 54| = 50 — even
 (5 → 6): |54 − 4| = 50 — even
(Only the smallest several are shown above — full set was enumerated in the solver.)
. Check cheapest possibilities
 The absolute cheapest edges are the two 11-cost edges (both odd).
 Any selection consisting of a single odd (e.g. cost = 11) is invalid because even = 0 < odd = 1.
 Two odd edges (11 + 11 = 22) would have odd = 2, even = 0 → still invalid.
 To satisfy parity, we need at least one even assignment in the nal set (or an equal number of even
and odd with evens ≥ odds).
 The smallest even-cost edge is 26 (1 → 3). Any cheaper combination that satis es parity would
have to sum to < 26 and include at least one even — but there is no even with cost < 26 (next evens
are 50). Thus no valid set has total < 26.
. Chosen optimal assignment
 Pick (1 → 3) with cost 26 (even).
. Parity check and nal cost
 even = 1, odd = 0 → satis es even ≥ odd.
Total cost = 26.
Case 2
Input:
6
 45
 6
 38
 6
 15
 38
Output:
30
Explanation:
Allowed assignments and costs (sorted)
Smallest-cost candidate assignments:
 (1 → 3): |45 − 38| = 7 — odd
 (1 → 6): |45 − 38| = 7 — odd
 (2 → 5): |6 − 15| = 9 — odd
 (4 → 5): |6 − 15| = 9 — odd
 (3 → 5): |38 − 15| = 23 — odd
 (5 → 6): |15 − 38| = 23 — odd
 (1 → 5): |45 − 15| = 30 — even ← smallest even
 (2 → 3): |6 − 38| = 32 — even
 (2 → 6): |6 − 38| = 32 — even
 (3 → 4): |38 − 6| = 32 — even
 (4 → 6): |6 − 38| = 32 — even
 (1 → 2): |45 − 6| = 39 — odd
 (1 → 4): |45 − 6| = 39 — odd
. Check cheapest possibilities
 There are many edges with cost < 30, but the cheapest ones are odd (7, 9, 23, etc.).
 A single odd edge is invalid (even = 0 < odd = 1).
 Combining two small odd edges (e.g. 7 + 7 = 14) still results in odd = 2, even = 0 which is invalid.
 Any set that satis es parity must include at least one even edge. The smallest even edge available
is cost 30 (1 → 5). There is no even with cost < 30 in this instance.
 Therefore no valid assignment set can have total < 30.
. Chosen optimal assignment
 Pick (1 → 5) with cost 30 (even).
. Parity check and nal cost
 even = 1, odd = 0 → valid.
Total cost = 30.
Case 3
Input:
6
 6
 59
 1
 25
 
59
50
Output:
24
Explanation:
Allowed assignments and costs (sorted)
 Smallest candidate edges:
 (1 → 3): |6 − 1| = 5 — odd
 (2 → 6): |59 − 50| = 9 — odd
 (5 → 6): |59 − 50| = 9 — odd
 (1 → 4): |6 − 25| = 19 — odd
 (3 → 4): |1 − 25| = 24 — even ← smallest even
 (4 → 6): |25 − 50| = 25 — odd
 (2 → 4): |59 − 25| = 34 — even
 (4 → 5): |25 − 59| = 34 — even
 (1 → 6): |6 − 50| = 44 — even
 (3 → 6): |1 − 50| = 49 — odd
 (1 → 2): |6 − 59| = 53 — odd
 (1 → 5): |6 − 59| = 53 — odd
 (2 → 3): |59 − 1| = 58 — even
 (3 → 5): |1 − 59| = 58 — even
. Check cheapest possibilities
 The very cheapest edges (5, 9, 9, 19) are odd. Any single odd is invalid. Two odds alone are invalid
as well (odd would exceed even).
 The smallest even-cost edge is 24 (3 → 4). There is no even with cost < 24, so you cannot form a
valid set whose total is smaller than 24.
 Combinations that include the small odds plus an even would have total ≥ (small odd + smallest
even) ≥ 5 + 24 = 29 > 24, so they are worse than taking the single even 24.
. Chosen optimal assignment
 Pick (3 → 4) with cost 24 (even).
. Parity check and nal cost
 even = 1, odd = 0 → valid.
Total cost = 24
'''

N=int(input())
L=[]
ev=[]
for i in range(N):
    L.append(int(input()))

for j in range(N-1):
    for i in range(j+1,N):
        a=abs(L[i]-L[j])
        if a%2==0 and a!=0:
            ev.append(a)
if ev:
    print(min(ev))
else:
    print("-1")