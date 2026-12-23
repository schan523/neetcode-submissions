class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        lefts = [-1] * len(heights)
        rights = [len(heights)] * len(heights)

        for i in range(len(heights)):
            while stack and heights[i] <= heights[stack[-1]]:
                stack.pop()
            if stack:
                lefts[i] = stack[-1]
            stack.append(i)
            
        stack = []    
        for j in range(len(heights)-1, -1, -1):
            while stack and heights[j] <= heights[stack[-1]]:
                stack.pop()
            if stack:
                rights[j] = stack[-1]
            stack.append(j)

        res = 0
        for i in range(len(heights)):
            res = max(res, heights[i] * (rights[i]-lefts[i]-1))

        return res