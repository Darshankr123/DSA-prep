def find_fact(n):
    if n == 1:
        return 1
    return n*find_fact(n-1)

x = find_fact(4)
print(x)
