import random

l=[]

def sp(n):
    return [random.randint(-20,20) for _ in range(n)]

l=sp(int(input("spisok")))
print(l)

def func1(c):
    i=[1 for x in l if x<c]
    u=[abs(x) for x in l]

    return sum(i), sum(u)


print(func1(int(input("element"))))

