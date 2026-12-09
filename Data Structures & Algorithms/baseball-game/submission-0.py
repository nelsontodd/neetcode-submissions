class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = [0]
        for op in operations:
            if op == "+":
                scores.append(scores[-1] + scores[-2])
            elif op == "C":
                scores.pop()
            elif op == "D":
                scores.append(scores[-1]*2)
            else:
                scores.append(int(op))
        print(scores)
        return sum(scores)
