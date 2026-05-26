# def func(x, n):
#     if n == 0:
#         return
#     print(x)
#     func(x, n-1)
#
# func(15, 5)

# def printNNums(x,n):
#     if x > n:
#         return
#     printNNums(x+1,n)
#     print(x)
#
#
# printNNums(1,10)

def func(n):
    if n < 1:
        return
    func(n-1)
    print(n)


func(5)


