class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count[3] = 3
        # count[2] = 2
        # count[1] = 1

        count = {}
        freq = [[] for _ in range(len(nums)+1)]
        output = []

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for key, val in count.items():
            freq[val].append(key)

        # [[1],[2],[3],[],[],[]]
         #[[], [7]]
        
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                if k !=0:
                    output.append(num)
                    k-=1
                else:
                    return output
        return output
