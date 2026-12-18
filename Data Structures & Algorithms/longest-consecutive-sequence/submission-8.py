class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxSequence = 0
        i = 0

        while i < len(nums):
            j = 0
            count = 0
            if nums[i]-1 not in numSet:
                # start of sequence
                while j < len(nums) and nums[i] + j in numSet:
                    j+=1
                    count+=1
            i +=1
            maxSequence = max(count, maxSequence)
        return maxSequence
        
                


        