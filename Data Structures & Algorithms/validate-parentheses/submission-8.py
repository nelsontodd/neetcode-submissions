class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        def get_opposite(char):
            if char == ']':
                return '['
            elif char == ')':
                return '('
            else:
                return '{'
        for i in s:
            if i in ['(', '[', '{']:
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                char = stack.pop()
                if char != get_opposite(i):
                    return False
        if len(stack) != 0:
            return False
        return True
