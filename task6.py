import random

def sp(n):
    return [random.randint(-20, 20) for _ in range(n)]

def func(lst):
    j = 0
    for i in  range(len(lst)):
        print(i,j)
        if lst[i] > 0:
            lst[i], lst[j] = lst[j], lst[i]
            j += 1
    return lst


l = sp(int(input()))
print("До:", l)
func(l)
print("После:", l)
