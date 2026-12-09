class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) %2 != 0:
            return False
        chars = {'{':'}', '[':']', '(':')'}
        stack = []
        for i in range(len(s)):
            if s[i] in chars.values():
                if len(stack) > 0 and chars[stack[-1]] == s[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(s[i])
        if len(stack) == 0:
            return True
        return False