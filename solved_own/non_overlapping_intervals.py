class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        n = len(intervals)
        i = 0
        ans = 0
        while i < n:
            curr = intervals[i]
            j = i+1
            while j < n and intervals[j][0]<curr[1]:
                ans+=1
                j +=1
            i = j
        
        return ans