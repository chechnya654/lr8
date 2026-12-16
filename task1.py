import random

l=[]

def sp(n):
    return [random.randint(-20,20) for _ in range(n)]

l=sp(int(input("spisok")))
print(l)

def func1(c):
    ch=-1
    i=0
    u=0
    y=0
    for x in l:
        ch+=1
        if x<c: i+=1
        u+=abs(x)
        if y==0: y=x
        elif ch%2!=0: y*=x
    return i,u,y


print(func1(int(input("element"))))

