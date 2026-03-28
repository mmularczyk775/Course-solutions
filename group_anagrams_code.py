from collections import defaultdict
from typing import List  # Important for VS Code to understand List[str]

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        
        for word in strs:
            sorted_word = "".join(sorted(word))
            anagram_map[sorted_word].append(word)
            
        return list(anagram_map.values())

# --- THIS PART RUNS THE PROGRAM ---
if __name__ == "__main__":
    # 1. Create an "instance" of your class
    solution = Solution()
    
    # 2. Define some test data
    test_input = ["eat", "tea", "tan", "ate", "nat", "bat"]
    
    # 3. Call the function and store the result
    result = solution.groupAnagrams(test_input)
    
    # 4. Print the result so you can see it in the VS Code Terminal
    print("Grouped Anagrams:")
    print(result)
