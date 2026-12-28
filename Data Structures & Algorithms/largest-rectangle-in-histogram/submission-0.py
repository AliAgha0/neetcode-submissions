class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0
        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height:
                index, h = stack.pop()
                best = max(best, h * (i - index))
                start = index
            stack.append((start, height))
        for start, height in stack:
            best = max(best, height * (len(heights) - start))
        return best