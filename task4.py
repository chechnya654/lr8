import random


l=[]

def sp(n):
    return [random.randint(-20,20) for _ in range(n)]

l=sp(int(input("spisok")))
print(l)

def func1():
    newl=[]
    for x in l:
        if x != 0:
            newl.append(x)
        else:
            newl.append(random.randint(-20,-1))

    return newl

def func2():
    nl=[]
    for x in l:
        if x%2==0 and x!=0:
            nl.append(x*-1)
        else:
            nl.append(x)

    return nl

print(func1())
print(func2())