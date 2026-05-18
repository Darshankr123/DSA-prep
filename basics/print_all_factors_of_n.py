n = 15
result = []
# num = n

'''
Thia approach takes O(n) time complexity

Space complexity is : O(k) -> where k is the factors of n
 
'''
# for i in range(1,num):
#     if n % i == 0:
#         result.append(i)


'''
Thia approach takes O(n/2) time complexity -> because we are going only for half of the num
more the half of the num no any num will divide the n

Space complexity is : O(k) -> where k is the factors of n

'''
# num = n//2

# for i in range(1,num):
#     if n % i == 0:
#         result.append(i)
#
# result.append(n)

# MORE OPTIMAL SOLUTION

'''
Thia approach takes O(sqrt of n) time complexity -> because we are going for only square 
root of the num

if i need the sort and give the result then the time complexity will be  O(sqrt of n) + O(n log n)

more the half of the num no any num will divide the n

Space complexity is : O(k) -> where k is the factors of n

'''

from math import sqrt
n=36
num = int(sqrt(n))

for i in range(1,num+1):
    if n%i==0:
        result.append(i)
        if n//i != i:
            result.append(n//i)
print(result)

result.sort()
print(result)
