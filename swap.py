# Way 1
a = 10
b = 45
c = a
a = b
b = c
print(a)
print(b)

# Way 2
a = 10
b = 45
a = a+b
b = a - b
a = a - b
print(a)
print(b)

# Remove Dupilcates
def rd(a):
    m = set(a)
    n = list(m)
    return n
a = [32, 55, 67, 23, 23, 67, 3, 12, 12]
m = rd(a)
print(m)