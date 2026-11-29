class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')': '(',
            '}' : '{',
            ']' : '['
        }
        stack = []
        for value in s:
            if value in pairs:
                if not stack or stack[-1] != pairs[value]:
                    return False
                stack.pop()
            else:
                stack.append(value)
        
        return not stack