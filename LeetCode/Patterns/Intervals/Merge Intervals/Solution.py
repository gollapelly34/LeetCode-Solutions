class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        start = intervals[0][0]
        end = intervals[0][1]
        res = []

        for i in range(1,len(intervals)):
            if intervals[i][0] <= end:
                end = max(end,intervals[i][1])
            
            else:
                res.append([start,end])
                start = intervals[i][0]
                end = intervals[i][1]

        res.append([start,end])
        return res
    
