class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []  # pair: [temp, index]
        for i,n in enumerate(temperatures):
            while stack and n > stack[-1][0]:
                stackT,stackInd = stack.pop()
                res[stackInd] = i-stackInd
            stack.append((n,i))
        return res