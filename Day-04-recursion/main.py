# example of head recursion
# def greet(count):
#     print("anirud")
#     count += 1
#     if count > 3:
#         return
#     greet(count)
#
#
#
# greet(0)

# example of tail recursion (Back tarcking)

def func(count):
    if count == 4:
        return
    count += 1
    func(count)
    print("Anirudh")

func(0)

'''
Time complexity is O(n+1) because the function is 
getting called n+1 times which is almost equal to O(n)

Space complexity is O(n+1) because the function is storing 
value in stack space once the function ends it is getting removing 
from the stack n+1 times which is almost equal to O(n)
'''