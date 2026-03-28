class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        checked = [0]
        current = []
        output = []

        for i in intervals:
            if not output or output[-1][1] <i[0]:
                output.append(i)

            else:
                if output [-1][1]<i[1]:
                    output [-1][1]= i[1]

        
        return output
