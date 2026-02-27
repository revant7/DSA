def add(n):
    if n == 0:
        return 0
    sum = n + add(n-1)
    return sum
print(add(9))