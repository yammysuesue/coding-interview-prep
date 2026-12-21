# 我的思路，精简版
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch for ch in s if ch.isalnum()).lower()
        n = len(cleaned)

        cleaned_left = cleaned[: n // 2]
        cleaned_right = cleaned[(n + 1) // 2 :][::-1]

        return cleaned_left == cleaned_right
        