class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        
        
        start =  newInterval[0]
        end = newInterval[1]
        res = []
        i = 0

        while i < len(intervals) and intervals[i][1] < start:
            res.append(intervals[i])
            i += 1

        while i< len(intervals) and intervals[i][0] <= end :
            start = min(start,intervals[i][0])
            end = max(end,intervals[i][1])
            i += 1
        res.append([start,end])

        while i< len(intervals):
            res.append(intervals[i])
            i += 1



        return res





           