class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().strip()
        s = "".join(char for char in s if char.isalnum())
        print(s)
        if len(s) == 0 or len(s) == 1:
            return True
        left = 0
        right = len(s) - 1
        while left <= right:
            if s[left] == s[right] and left != right:
                left += 1
                right -= 1
            elif left == right and s[left] == s[right]:
                return True
            else:
                return False
        return True
