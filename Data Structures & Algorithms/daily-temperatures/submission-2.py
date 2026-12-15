class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n  = len(temperatures)
        ans = [0]*n

        stack  = []

        for i in range(n):
            while stack and temperatures[stack[-1]]<temperatures[i]:
                left = stack.pop()
                ans[left] = i-left
            stack.append(i)
        return ans