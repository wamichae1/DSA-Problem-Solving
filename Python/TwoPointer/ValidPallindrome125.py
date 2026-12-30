class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l].isalnum() and s[r].isalnum():
                if s[l].lower() != s[r].lower():#Doesn't error on ints
                    return False
                else:
                    r -= 1
                    l += 1
            else:
                if not s[r].isalnum():
                    r -= 1
                if not s[l].isalnum():
                    l += 1
        return True

#Optimized and Clear
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            else:
                if s[l].lower() != s[r].lower():
                    return False
                r -= 1
                l += 1
        return True