class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # 7, 4, 1, 0
        # 1, 2, 2, 1

        # 10, 8, 5, 3, 0
        # 2, 4, 1, 3, 1
        stack = []

        sort = sorted(zip(position, speed), reverse=True)

        for pos, speed in sort:
            time = (target-pos)/speed
            if stack and time > stack[-1]:
                stack.append(time)
            elif not stack:
                stack.append(time)
        return len(stack)




        