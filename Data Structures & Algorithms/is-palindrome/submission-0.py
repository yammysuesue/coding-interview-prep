class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch for ch in s if ch.isalnum()).lower() # 过滤后统一大小写
        n = len(cleaned)

        if n % 2 == 1:
            cleaned_left = cleaned[: (n - 1) // 2]
            cleaned_right = cleaned[(n + 1) // 2 : n][::-1]
        else:
            cleaned_left = cleaned[: n // 2]
            cleaned_right = cleaned[ n // 2 : n][::-1]

        if cleaned_left == cleaned_right:
            return True
        else:
            return False
