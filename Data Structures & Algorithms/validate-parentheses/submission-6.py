class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {"]":"[", "}":"{", ")":"("}
        stack = []
        #[]()
        #[()]
        for char in s:
            if char in brackets:
                if stack and stack[-1] == brackets[char]:
                    stack.pop()
                    continue
            stack.append(char)
        return len(stack) == 0

        