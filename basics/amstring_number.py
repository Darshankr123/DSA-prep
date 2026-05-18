n = 153

num = n
x = 0
num_of_digits = len(str(n))

while num > 0:
    digit = num%10
    x += digit**num_of_digits
    num = num // 10

if n == x:
    print(f"{n} is Armstrong number")
else:
    print(f"{n} is not an Armstrong number")

'''
Time complexity of the armstrong number
approach is O(log10(n))

Space complexity in O(1)
'''