# nums = [5,6,7,7,1,9,111,1,1,5,1,1]
#
# hash_map = {}
#
# for num in nums:
#     if num in hash_map:
#         hash_map[num] += 1
#     else:
#         hash_map[num] = 1
#
# print(hash_map)

# n = [5,3,2,2,1,5,5,7,5,10]
# m = [10,111,1,9,5,67,2]
#
# hash_list = [0]*11
#
# for num in n:
#     hash_list[num] += 1
# hash_map = {}
# for num in m:
#     if num < 1 or num > 10:
#         hash_map[num] = 0
#     else:
#         hash_map[num] = hash_list[num]
#
# print(hash_map)
# hash_map = {}
# for num in n:
#     hash_map[num] = hash_map.get(num,0)+1
#
# print(hash_map)
#
# new_map = {}
#
# for num in m:
#     if num in hash_map:
#         new_map[num] = hash_map[num]
#     else:
#         new_map[num] = 0
#
# print(new_map)

# s="azyxyyzaaaa"
# q=['d','a','y','x']

# hash_list = [0]*27
#
# for char in s:
#     hash_list[ord(char)-97] += 1
#
# alpha_map = {}
#
# for char in q:
#     # print(ord(char)-97)
#     if char in s:
#         alpha_map[char] = hash_list[ord(char)-97]
#         # print(ord(char)-97)
#     else:
#         alpha_map[char] = 0
#
# print(alpha_map)

# print(hash_list)

# hash_map = {}
#
# for char in s:
#     hash_map[char] = hash_map.get(char,0)+1
#
# # print(hash_map)
# new_map = {}
# for char in q:
#     if char in hash_map:
#         new_map[char] = hash_map[char]
#     else:
#         new_map[char] = 0
#
# print(new_map)

