class Solution:
    def isValid(self, s: str) -> bool:
        def _check(x, y):
            if x == '{' and y != '}':
                return False
            if x == '(' and y != ')':
                return False
            if x == '[' and y != ']':
                return False
            return True
        if len(s) % 2 != 0:
            return False
        if len(s) == 2:
            return _check(s[0], s[1])
        half = int(len(s)/2)
        first = s[:half]
        second = s[half::]
        stack = list(zip(first, second[::-1]))
        f = True
        i = 0
        while f and i < half:
            x, y = stack[i][0], stack[i][1]
            print(x,y)
            f = _check(x,y)
            i+=1
        return f