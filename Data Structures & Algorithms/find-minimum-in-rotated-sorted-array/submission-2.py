class Solution:
    def findMin(self, nums: List[int]) -> int:

        l,r = 0, len(nums) - 1
        ans = nums[0]

        while l<=r and nums[l]>nums[r]:

            mid = (l+r)//2
            ans =  nums[mid]

            if nums[mid] >= nums[l]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid - 1

        return min(nums[l], ans)

        