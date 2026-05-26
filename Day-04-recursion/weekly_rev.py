from itertools import chain
from math import *
from os import pread

# n = 5873

# num = n
# Extraction of digits

# while n > 0:
#     ld = n%10
#     print(ld)
#     n = n//10

# Count of a digit
# count  = 0
# while n>0:
#     # ld = n%10
#     count+=1
#     n = n//10

# optimal approach with the help of log base 10
#
# count = int(log10(n)+1)
#
# print(count)

# reverse of a number
# rev = 0
# x = 121
# num = x
#
# while num > 0:
#     ld = num % 10
#     rev = rev * 10 + ld
#     num = num // 10
#
# # print(num,rev)
# print(f"x is : {x} ")
# print(f"rev is : {rev}")
# if x == rev:
#     print("Palindrome")
# else:
#     print("not a palindrome")

# num = 153
# x = num
# sum = 0
# while num > 0:
#     ld = num % 10
#     sum += ld**3
#     num = num//10
# print(x)
# print(sum)

# num = 36
# x = int(num/2)+1
# y = int(sqrt(num))
# nums = []
# for i in range(1,y):
#     if num % i == 0:
#         nums.append(i)
#         if num // i != i:
#             nums.append(num//i)
#
#
# nums.append(num)

# print(nums)

nums = [5,6,7,7,1,9,111,1,1,5,1,1]

# freq_map = {}
#
# for i in range(len(nums)):
#     if nums[i] in freq_map:
#         freq_map[nums[i]] += 1
#     else:
#         freq_map[nums[i]] = 1
#
# print(freq_map)

# hash_map = {}
#
# for i in range(len(nums)):
#     hash_map[nums[i]] = hash_map.get(nums[i],0)+1
#
# print(hash_map)

# hashing

# n = [5,3,2,2,1,5,5,7,5,10]
# m = [10,111,1,9,5,67,2]
#
# # hash_list = [0]*11
# hash_map = {}
#
#
# freq_map = {}

# for num in range(len(n)):
    # print(n[num])
    # hash_list[n[num]] += 1
    # hash_map[n[num]] = hash_map.get(n[num],0)+1


# print(hash_list)
# print(hash_map)
# for num in range(len(m)):
#     # print(m[num])
#     if m[num] <= 10:
#         freq_map[m[num]] = hash_map[m[num]]
#     else:
#         freq_map[m[num]] = 1
#     # freq_map[m[num]] = freq_map.get(m[num],0)+1
#
# print(freq_map)
#
# print(freq_map)

# for num in range(len(m)):
#     if m[num] in hash_map:
#         freq_map[m[num]] = hash_map[m[num]]
#     else:
#         freq_map[m[num]] = 1
#
# print(freq_map)

# n = [5,3,2,2,1,5,5,7,5,10]
# m = [10,111,1,9,5,67,2]
#
# hash_map = {}
# freq_map = {}
# for num in range(len(n)):
#     hash_map[n[num]] = hash_map.get(n[num],0)+1
#
# print(hash_map)
#
# for num in range(len(m)):
#     if m[num] in hash_map:
#         freq_map[m[num]] = hash_map[m[num]]
#     else:
#         freq_map[m[num]] = 0
#
# print(freq_map)

s = "azyxyyzaaaadb"
q = ['a','z','y','x']

hash_list = [0]*26

# # print(hash_list)
#
# for char in s:
#     hash_list[ord(char)-97]+=1
#
# # print(hash_list)
# freq_map = {}
# for char in q :
#     freq_map[char] = hash_list[ord(char)-97]
#
# print(freq_map)


hash_map = {}
freq_map = {}

for chr in s:
    hash_map[chr] = hash_map.get(chr,0)+1
print(hash_map)

for chr in q:
    freq_map[chr] = hash_map[chr]

print(freq_map)