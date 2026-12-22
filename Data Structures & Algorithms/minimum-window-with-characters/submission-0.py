class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        count_t = {}
        for ch in t:
            count_t[ch] = count_t.get(ch, 0) + 1
        
        count_win = {}
        left = 0
        formed = 0
        required = len(count_t)

        min_len = float('inf')
        min_start = 0

        for right in range(len(s)):
            ch = s[right]
            count_win[ch] = count_win.get(ch, 0) + 1

            if ch in count_t and count_win[ch] == count_t[ch]:
                formed += 1
            
            while formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_start = left
                
                left_ch = s[left]
                count_win[left_ch] -= 1

                if left_ch in count_t and count_win[left_ch] < count_t[left_ch]:
                    formed -= 1
                
                left += 1
            
        if min_len == float('inf'):
            return ""
        return s[min_start : min_start + min_len]