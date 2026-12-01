class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        for i in range(len(numbers)):
            number_needed = target - numbers[i]

            left = i + 1
            right = len(numbers) - 1

            while left <= right:
                middle = (left+right) // 2
                if numbers[middle] == number_needed:
                    return[i + 1, middle + 1]
                elif numbers[middle] < number_needed:
                    left = middle + 1
                elif numbers[middle] > number_needed:
                    right = middle - 1

        return []
        