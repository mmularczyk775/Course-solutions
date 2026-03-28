class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word1 = []
        word2 = []
        for a in s:
            # print (a)
            word1.append(a)
        word1.sort()
            # print(word1)
        for b in t:
            word2.append(b)
        word2.sort()
            # print (word2)
        
        if word1 == word2:
            return True
        else:
            return False

