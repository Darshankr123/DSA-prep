s="azyxyyzaaaa"
q=['d','a','y','x']

hash_map={}

for char in s:
    hash_map[char] = hash_map.get(char,0)+1


new_map = {}
for y in q:
    if y in hash_map:
        new_map[y] = hash_map[y]
    else:
        new_map[y] = 0
print(new_map)
