class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # For each number, that is going to be the target
        # -1: 0 + -4 = -4,
        # [-4, -1, -1, 0, 1, 2]
        nums.sort()

        ans = []
        
        for i, num in enumerate(nums):
            if num > 0:
                continue
            if i > 0 and num == nums[i-1]:
                continue
            l = i+1
            r = len(nums) - 1
            while l < r:
                sumTotal = num + nums[l] + nums[r]
                if sumTotal < 0:
                    l += 1
                elif sumTotal > 0:
                    r -= 1
                else:
                    ans.append([num, nums[l], nums[r]])
                    l +=1
                    r -=1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return ans
       

        