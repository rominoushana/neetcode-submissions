class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # we want the indicies to be the furtherst apart but also the max height
        # even though 7 is the max height, 6 is used for the height
        # containing water is (j - i) * min(heights[j], heights[i]
        # [1,7,2,5,4,7,6,3]

        l = 0
        r = len(heights) - 1
        maxArea = 0

        while (l < r):
            area = (r-l) * min(heights[l], heights[r])
            maxArea = max(area, maxArea)

            if heights[l] < heights[r]:
                l+=1
            elif heights[l] > heights[r]:
                r-=1
            else:
                l+=1

        return maxArea




        