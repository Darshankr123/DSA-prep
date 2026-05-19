from itertools import count

n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

hash_list = [0]*11

'''
The time complexity of the approch in O(n+m)
Space complexity in O(1)
'''

# freq_map = {}
#
# for num in n:
#     hash_list[num]+=1
#
# for num in m:
#     if num < 1 or num > 10:
#         freq_map[num] = 0
#     else:
#         freq_map[num] = hash_list[num]
#
# print(freq_map)
hash_map = {}
for num in n:
    if num < 1 or num > 10:
        hash_map[num] = 0
    else:
        hash_map[num] += 1

print(hash_list)



