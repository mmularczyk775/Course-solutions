class Solution:
    def maxArea(self, height: List[int]) -> int:
        right_i=len(height)-1
        left_i= 0
        output = 0
        while left_i<right_i:
            s = min(height[left_i],(height[right_i]))*(right_i-left_i)
            output = max(output,s)

            if height[left_i] < height[right_i]:
                left_i +=1
            else:
                right_i -=1
                    
        return output
