class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # add to stack
        # if temp[i] > stack[-1], then pop and push temp[i]
        # if temp[i] < stack[-1], then add 
        # stack: 38, 40  
        # stack: 1, 
        # output: 1, r
        output = [0] * len(temperatures)
        stack = []

        for i, num in enumerate(temperatures): 
            while stack and num > stack[-1][0]:
                output[stack[-1][1]] = (i-stack[-1][1])
                stack.pop()
            stack.append((num, i))
        return output
        