class Solution:
    def countSubstrings(self, s: str) -> int:
        output = 0
        n =len(s)

        def check(left, right):
            count= 0 
            while left>=0 and right <n and s[left] == s[right]:
                count +=1
                left -=1
                right +=1
            return count

        for i in range(n):
            output += check (i,i)
            output += check (i,i+1)

        return output















        # output =0

        # def check(string):
        #     for a in range(len(string)//2):
        #         if string[a] == string[len(string)-1-a]:
        #             z=0
        #         else:
        #             return False
        #     return True 
        # for i in range (len(s)):
        #     for j in range (i+1, len(s)+1, 1):
        #         group = s[i:j]
        #         if check(group):
        #             # print(group)
        #             output +=1
        # return output
