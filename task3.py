import random

l=[]

def sp(n):
    return [random.randint(-20,20) for _ in range(n)]

l=sp(int(input("spisok")))
print(l)

def func1():
    maxc=max(l)
    ind=l.index(maxc)
    summa=0
    for x in range(ind+1, len(l)):
        summa+=l[x]
    return summa

def func2():
    otr=0
    pr=1
    for x in range(len(l)-1,-1, -1):
        if l[x]<0:
            otr += 1
            if otr == 2:
                break
        pr *= l[x]
    return pr


print(func1(), func2())


