# Problem 1: Max
def maxx(a):
    ans = a[0]
    for i in a:
        if i > ans:
            ans = i
    return ans

a = [32, 55, 67, 23, 23, 67, 3, 12, 12]
n = maxx(a)
print(n)

# Problem 2: Swap from the middle
def swap(a):
    c = len(a) //2
    b = a[:c+1]
    d = a[c:]
    ans = d + b
    return ans

a = [32, 55, 67, 23, 23, 67, 3, 12, 12]
n = swap(a)
print(n)

# Problem 3: Binary
def d(a, b):
    n = len(a)//2
    if b == a[n]:
        return n
    elif b > a[n]:
        ans = d(a[n:], b)
    else:
        ans = d(a[:n+1], b)
    return ans

a = [34, 45,67, 78, 90, 100, 677, 766, 6667]
b = 90
n = d(a, b)
print(n)
    