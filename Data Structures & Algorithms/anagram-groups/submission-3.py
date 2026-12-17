class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # First we go through each char in each string, and we count the number of chars for each string

        anagramList = defaultdict(list)
        
        for string in strs:
            # Create an array of 26 indices. Count the sum for each char
            charCount = [0] * 26
            for char in string:
                # We will get the index of position char - A to get the correct index and add 1
                charCount[ord(char)-ord("a")] +=1
            anagramList[tuple(charCount)].append(string)
        
        return list(anagramList.values())