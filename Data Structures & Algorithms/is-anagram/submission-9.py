class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we iterate through the first string. Count the number characters and put it into a map
        # we iterate through the second string, and we look through the map and subract


        charMap = {}

        if len(s) != len(t):
            return False

        for char in s:
            if char in charMap:
                charMap[char] +=1
            else:
                charMap[char] = 1

        for char in t:
            if char not in charMap or charMap[char] == 0:
                return False
            charMap[char] -= 1
        
        return True
        