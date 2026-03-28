class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # bool = False
        nums.sort()
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                return True
        return False


        for a in range(len(nums)):
            licznik = a
            lewy = nums[a]
            # print (f"petla_a{a}")
            for b in range(len(nums)-1 - a):
                # print (f"petla{b}")
                # print(lewy)
                # print(nums[b+a+1])
                if lewy == nums[b+a+1]:
                    # bool = True
                    # print(lewy)
                    # print(nums[licznik]+1)
                    # break;
                    return True
        return False
        # if bool == False:
        #     return False
        # else:
        #     return True

