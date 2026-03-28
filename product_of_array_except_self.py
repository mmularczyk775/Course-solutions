class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        output = [1] * len(nums)

        for a in range(1, len(nums), 1 ):
            left = left * nums[a-1]
            output [a] = output [a] * left
            # print(f"step1:{output}")

        for b in range(len(nums)-2, -1, -1):
            right = right * nums[b+1]
            output [b] = output [b] * right
            # print (f"step2:{output}")
        return output
            

            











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
