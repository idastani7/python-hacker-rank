A = set(map(int, input().split()))
n = int(input())
for _ in range(n):
    result = False
    B = set(map(int, input().split()))
    if B.intersection(A) == B and A > B: # if A >  B
        result = True
print(result)