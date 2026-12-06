class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxLen = ""
        total = 2 * len(s) - 1

        for i in range(total):
            center = i // 2
            if i % 2 == 0:
                # odd-length palindrome, single character center
                l = center
                r = center
                cur = s[center:center + 1]
            else:
                # even-length palindrome, center is between two characters
                l = center
                r = center + 1
                cur = ""

            while l >= 0 and r < len(s) and s[l] == s[r]:
                cur = s[l:r + 1]
                l -= 1
                r += 1
            if len(cur) > len(maxLen):
                maxLen = cur

        return maxLen