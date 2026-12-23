class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        
        stack = []
        pairs = {')':'(', '}':'{', ']':'['}

        for ch in s:
            if ch in pairs: # 是右括号
                # 栈空 或 栈顶不是对应的左括号 -> 非法
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
            
        return not stack