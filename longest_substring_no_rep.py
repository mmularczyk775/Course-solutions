class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letter = defaultdict(int)
        position = {}
        output = 0
        length = 0
        last_stop = 0
        i=0
        
        for a in range(len(s)):
            letter[s[a]] +=1
            length +=1
            if letter[s[a]] > 1:
                if 0:
                    
                    length = 1
                    letter [s[a]]-=1
                    letter.clear()
                    letter[s[a]]+=1
                    
                else:
                    length = a - position[s[a]]
                    for d in range( position[s[a]], last_stop-1,-1):
                        letter [s[d]] -=1
                        if letter[s[d]]<0:
                            letter[s[d]]=0
                        print(f"deleted  {s[d]}")
                    last_stop = position[s[a]]+1
                print ('powtorka')
                #     length -=1
                #     letter [s[a]]-=1
                
            output = max(output, length)
            position [s[a]]=a
            # print(output)
            print(length)

        return output


