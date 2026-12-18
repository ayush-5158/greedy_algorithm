class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x: x[1])
        n = len(points)
        arrow = 0
        i = 0
        while i < n:
            end = points[i][1]
            arrow+=1
            j = 0
            while j < n and points[j][0]<=end:
                j+=1
            i=j
        
        return arrow
            


# More optimal

class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        prev_end = points[0][1]
        arrow = 1
        for start,end in points:
            if start>prev_end:
                arrow += 1
                prev_end = end
        return arrow