# from count_digit import c

n = 36

# extraction of a digits
# while n > 0:
#     x = n%10
#     n = n//10
#     print(x)
#     # print(n)

from math import sqrt

result = []

x = int(sqrt(n))

for i in range(1,x+1):
    if n % i == 0:
        result.append(i)
        if n // i != i:
            result.append(n//i)

print(result)














