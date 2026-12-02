def con(arr):
    n = len(arr)
    if n == 0:
        return 0
    elif n == 1:
        return max(0, arr[0])

    inn = max(0, arr[0])
    exx = 0
    for i in range(1,n):
        new_inn = arr[i] + exx
        new_exx = max(inn, exx)
        inn, exx = new_inn, new_exx
    return max(inn, exx)

arr = [3, 2, 7, 10]
print("The maximum sum with no consecutive elements: ", con(arr))