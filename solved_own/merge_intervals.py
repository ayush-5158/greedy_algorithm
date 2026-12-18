class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        n = len(intervals)
        ans = []
        i = 0
        while i < n:
            start = intervals[i][0]
            end = intervals[i][1]
            j = i
            while j<n and intervals[j][0]<=end:
                end = max(end,intervals[j][1])
                j+=1
            ans.append([start,end])

            i = j
        
        return ans