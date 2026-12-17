import random

def sp(n):
    return [random.randint(-20,20) for _ in range(n)]

l=sp(int(input("spisok")))
print(l)

def search(A:list, x:int, k = 0):
    for i in range(k, len(A)):
        if A[i] == x:
            return i

    return -1