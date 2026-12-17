class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # diff = target - nums[i]
        # diff is the number that want to see is available in the list
        # we have to use set because we don't want i and j to be similar
        # We want to return the indexes rather than the values'
        # 7-3 = 4 nums[4] = 0, then we check, is 4 in the set. if it is, then we do current index and the value of it


        diffMap = {}

        for i, val in enumerate(nums):
            diff = target - val
            if diff in diffMap:
                return [diffMap[diff], i]
            diffMap[val] = i


        