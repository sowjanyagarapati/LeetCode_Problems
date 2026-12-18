'''
125. Valid Palindrome use two pointers approach, to track the pointers on start and end as palindrome should have same letters on both ends.
ileft = 0, right = len(s)-1, if left==right, true else move the pointers
'''


#brute force

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum()).lower()
        rev = s[::-1]
        return s==rev

# Two pointers
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum()).lower()
        le = 0
        ri = len(s)-1
        if le==ri:
            return True
        for ch in s:
            if s[le]==s[ri]:
                le +=1
                ri-=1
            else:
                return False
        return True