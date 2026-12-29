class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # 4,10,23,25
        # 1, 1, 3

        i,j = 1,max(piles)
        ans = j
        while i<=j:
            mid = (i+j)//2
            total = 0
            for num in piles:
                total += math.ceil(num/mid)
            if total <= h:
                ans = mid
                j = mid - 1
            else:
                i = mid + 1
        return ans


        
        