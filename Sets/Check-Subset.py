x = int(input())

for _ in range(x):
    na = int(input())
    A = set(map(int, input().split()))
    nb = int(input())
    B = set(map(int, input().split()))

    if B.intersection(A) == A:
        print(True)
    else:
        print(False)