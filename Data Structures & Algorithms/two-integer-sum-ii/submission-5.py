class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # [1, 2, 3, 5, 8] target =  7
        # 8+1 = 9
        # 1 + 5 = 6
        # 2+4

        start, end = 0, len(numbers)-1

        while start < end:
            sumTotal = numbers[start] + numbers[end]
            if sumTotal > target:
                end -= 1
            elif sumTotal < target:
                start += 1
            else:
                return [start+1, end +1]

        