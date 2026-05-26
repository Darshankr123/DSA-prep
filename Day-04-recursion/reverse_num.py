import tempfile

# num = [5,7,3,2,6,1,5,9]
num = [2,4,1,7,6,3,8,9,5]
new_num = []

# def reverse_num(num,i,x):
#     if i >= x:
#         return
#
#     reverse_num(num,i+1,x)
#     new_num.append(num[i])
#
# reverse_num(num,0,len(num))
# print(new_num)

print(num)

def revers_num_in_specified_index(num,left,right,):
    # if left >= right:
    #     return
    # # temp = num[left]
    # # num[left] = num[right]
    # # num[right] = temp
    # num[left],num[right] = num[right],num[left]
    # revers_num_in_specified_index(num,left+1,right-1)
    while left < right:
        num[left],num[right] = num[right],num[left]
        revers_num_in_specified_index(num,left+1,right-1)
        break


revers_num_in_specified_index(num,2,5)

print(num)



