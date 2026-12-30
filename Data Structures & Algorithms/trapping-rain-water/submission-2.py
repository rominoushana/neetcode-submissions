class Solution:
    def trap(self, height: List[int]) -> int:

        i = 1
        maxLeft = [0]*len(height)
        maxRight = [0]*len(height)
        maxHeight = 0
        total = 0

        while i < len(height):
            h = height[i-1]
            maxHeight = max(h, maxHeight)
            maxLeft[i] = maxHeight
            i+=1
        
        j = len(height) - 2
        maxHeight = 0
        while j >= 0:
            h = height[j+1]
            maxHeight = max(h, maxHeight)
            maxRight[j] = maxHeight
            j-=1
        i = 0
        while i < len(height):
           water= min(maxLeft[i], maxRight[i]) - height[i] 
           if water > 0:
            total+= water
           i += 1
        
        return total

            
        