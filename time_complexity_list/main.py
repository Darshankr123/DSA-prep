my_list = [1,2,3,4,5,6,7,8]

# copying the list takes O(n) time complexity
new_list = my_list.copy()

# appending item to the list takes O(1) time complexity
new_list.append(10)

# pop at last index takes O(1) time complexity
new_list.pop()

# pop at the index will take O(n) time complexity
new_list.pop(1)

# insert at the index will take O(n) time complexity
new_list.insert(2,20)

# get item at an index will take O(1) time complexity
x = new_list.__getitem__(2)

# set item at an index will take O(1) time complexity
new_list.__setitem__(1,100)

# deleting item at an index will take O(n) time complexity
new_list.__delitem__(1)

# slicing an items in the list take O(k) time complexity, WHERE K IS THE LENGTH OF THE SLICE
y = new_list[2:4]

# deleting an slice item takes O(n) time complexity
new_list.__delitem__(slice(2,4))

# sorting will take O(n logn) time complexity
new_list.sort()

# checking if item is in list will take 0(n) time complexity
# print(20 in new_list)

# both min and max will take O(n) time complexity
min(new_list)
max(new_list)

# len of list will take O(1) time complexity
len(new_list)

# print(new_list)

# checking an item in a set will take O(1) time in Average case and O(n) worst case
my_set = {5,2,6,9,1,67,15}

# print(15 in my_set)

# DICT

my_dict = {
    "a":1,
    "b":2,
    "c":3
}

# checking the key is in dict takes O(1) in avrage case and O(n) in worst case
print('a' in my_dict)