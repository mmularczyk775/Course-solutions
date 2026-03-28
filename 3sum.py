class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        output = []
        nums.sort()
        for x in range(len(nums)-2):
            j=x+1
            k= len(nums)-1
            if x>0 and nums[x] == nums[x-1]:
                continue
            
            while j<k:
                suma = nums[x]+nums[j]+nums[k]

                if suma == 0:

                    output.append([nums[x], nums[j], nums[k]])

                    while j<k and nums[j+1] == nums[j]:
                        j+=1

                    while j<k and nums[k-1] == nums[k]:
                        k-=1

                    j+=1
                    k-=1

                if suma < 0:
                    j +=1

                if suma > 0:
                    k -=1

        return output



