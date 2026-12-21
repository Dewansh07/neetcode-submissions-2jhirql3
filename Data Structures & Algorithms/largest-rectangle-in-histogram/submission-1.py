class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # n = len(heights)

        # if n == 1:
        #     return heights[0]
        # max_height = 0

        # for i in range(1, n):
        #     if heights[i] != 0 and heights[i-1]==0:
        #         max_height = heights[i]
        #     elif heights[i-1] != 0 and heights[i] == 0:
        #         max_height = heights[i-1]
        #     elif heights[i] ==0 and heights[i-1]==0:
        #         continue
        #     else:
        #         max_height = max(max_height, min(heights[i], heights[i-1])*2)
        # return max_height

        stack = []
        max_area = 0
        heights.append(0)

        for i,h in enumerate(heights):
            while stack and heights[stack[-1]]>h:
                height = heights[stack.pop()]

                left = stack[-1] if stack else -1
                width = i-left-1

                max_area = max(max_area, height*width)
            stack.append(i)
        return max_area
        