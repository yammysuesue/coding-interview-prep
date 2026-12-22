from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)        # 目标字符及所需次数
        window = {}              # 当前窗口字符计数
        left = 0
        formed = 0               # 已经满足需求的字符种类数
        required = len(need)     # 需要满足的总种类数

        min_len = float('inf')   # 记录最短长度
        min_start = 0            # 记录最短窗口起点

        for right in range(len(s)):
            ch = s[right]
            window[ch] = window.get(ch, 0) + 1

            # 如果当前字符是需要的，并且数量刚好达到需求
            if ch in need and window[ch] == need[ch]:
                formed += 1

            # 当窗口已经覆盖所有需要的字符，尝试收缩左边界
            while formed == required and left <= right:
                # 更新最短窗口
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_start = left

                left_ch = s[left]
                window[left_ch] -= 1

                # 如果移出后不满足需求了，formed 减 1，窗口失效
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1

                left += 1

        if min_len == float('inf'):
            return ""
        return s[min_start : min_start + min_len]