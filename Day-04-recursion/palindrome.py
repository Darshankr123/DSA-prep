s = "ANBCDDCBNA"
#
# n = len(s)
# left = 0
# right = n-1
#
# while left < right:
#     if s[left] != s[right]:
#         print("not a palindrome")
#         break
#     left+=1
#     right-=1

def checkPlandrome(str,left,right):
    if left >= right:
        return True
    if str[left] != str[right]:
        return False

    return checkPlandrome(str,left+1,right-1)


x = checkPlandrome(s,0,len(s)-1)

print(x)