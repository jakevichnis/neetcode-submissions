class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        if left == right:
            return True
        while left < right:
            if not s[left].lower().isalnum():
                left += 1
                continue
            elif not s[right].lower().isalnum():
                right -= 1
                continue
            if s[left].lower() == s[right].lower():
                left += 1
                right -= 1
                if left == right and s[left] == s[right]:
                    return True
            else:
                return False
        return True