# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, r = 0, n
        middle = (r - l) // 2
        g = middle if middle > 0 else 1
        answer = guess(g)
        while answer != 0:
            answer = guess(g)
            increment = (r - l) // 2
            if increment == 0:
                increment = 1
            if answer == 1:
                # Increment
                l = g
                g += increment
            elif answer == -1:
                # Decrement
                r = g
                g -= increment
        return g
        