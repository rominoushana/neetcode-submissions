class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        letterCount = {}
        for letter in s1:
            letterCount[letter] = letterCount.get(letter, 0) + 1
        
        # What we can do is keep a count of letters for s1 
        # a = 1, b = 1, c = 1
        i = 0
      
        #increment i until it reaches length of s1
        
        while i+len(s1)-1 < len(s2):
            letterCountB = {}
            for j in range(len(s1)):
                letterCountB[s2[i+j]] = letterCountB.get(s2[i+j], 0) + 1
            if letterCountB == letterCount:
                return True
            i+=1
        
        return False

            
            
            
