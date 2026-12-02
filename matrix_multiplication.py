def mcm(m, n, p):
    if n == p:
        return 0
    _min = float('inf')
    for i in range(n, p):
        count = (mcm(m,n,i) + mcm(m, i+1, p) + m[n-1] * m[i] * m[i])
        if count < _min:
            _min = count
    return _min

arr = [1,2,3,4,3]
N = len(arr)
result = mcm(arr,1,N-1)
print(f"Minimum number of muliplication is:  {result}")