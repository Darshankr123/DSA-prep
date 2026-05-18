n = 5873

reversed_num = 0
num = n

while num > 0:
    digit = num % 10
    num = num // 10
    reversed_num = reversed_num * 10 + digit
    # print(num)
    # print(digit)

print(reversed_num)

'''
Time complexity of the reversing a number
approach is O(log10(n))

Space complexity in O(1)
'''