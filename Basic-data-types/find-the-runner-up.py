"""
Using sets, sorted function and spliting strings
Section: Basic Data Types
"""
if __name__ == '__main__':
    n = int(input())
    arr = set(map(int, input().split()))
    second_top = sorted(arr)[-2]
    print(second_top)
    # top = max(arr)
    # print(max(i for i in arr if i < top))
    
