class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i=0
        count = defaultdict(int)
        output = 0
        for a in range(len(s)):
            count[s[a]] +=1
            max_count= max(count.values())
            window = a - i + 1
            if window - max_count > k:
                count[s[i]]-=1
                i+=1
        output = max(output, a - i + 1)
            
        print(count)
        return output
