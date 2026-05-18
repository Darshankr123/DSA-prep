from math import *

n=511117
num = n
count = 0


# approach 1
while num > 0:
    num = num//10
    count+=1
    # print(count)

print(f"count of a digit : {count}")

'''
Time complexity of the above approach 
is log base 10 (num) because it is constantly 
getting divided by 10 O(log10(n))

Space complexity is O(1)
because we creating only two variables
'''


# approach 2

# def countDigit(num):
#     return int(log10(num)+1)
#
# print(countDigit(num))