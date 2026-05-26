#
# def func(sum,i,n):
#     if i > n:
#         print(sum)
#         return
#     # sum += i
#     # print(sum)
#     func(sum+i,i+1,n)
#
#
# func(0,0,10)
#

# functional recursion


def func(n):
    if n == 1:
        return 1

    return n*func(n-1)

x = func(5)
print(x)