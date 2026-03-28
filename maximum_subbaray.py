class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        biggest_sum = nums[0]
        current = 0
        
        for a in nums:
            if current < 0:
                current = 0
            
            print(a)

            current += a
            print (current)
            
            if current > biggest_sum:
                biggest_sum = current
                
        return biggest_sum






        # biggest_sum = nums[0]
        # for a in range(len(nums)):
        #     current = 0
        #     current_rev=0

        #     for b in range (a+1):
        #         current = current+nums[b]
        #         # print(f"current:{current}")
        #         if current > biggest_sum:
        #             biggest_sum = current

        #     for c in range (a+1):
        #         # print(c)
        #         current_rev = current_rev+nums[a-c]
        #         if current_rev>biggest_sum:
        #             biggest_sum = current_rev


        #     # print(biggest_sum)

        # return biggest_sum
            
