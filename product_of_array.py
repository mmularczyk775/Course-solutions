class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        output = [1] * len(nums)

        for a in range(len(nums)):
            left = left * nums[a]
            output [a] = output [a] * left

        for b in range(len(nums)-1, -1, -1):
            right = right * b
            output [b] = output [b] * right
        
        print (output)
            

            











        ##version1
        # output = []
        # for a in range(len(nums)):
        #     iterators = list(range(len(nums)))
        #     iterators.remove(a)
        #     multiply = 1
        #     for x in iterators:
        #         multiply = multiply * nums[x]
                
        #     output.append(multiply)
        #     # print(output)
        # return output
