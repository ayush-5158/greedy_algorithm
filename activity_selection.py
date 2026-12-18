'''
Given two arrays start[] and finish[], where start[i] and finish[i] represent the start time and finish time of the i-th activity, find the maximum number of activities that a single person can perform.

A person can perform only one activity at a time, and no two selected activities can overlap. If an activity finishes at time x, the next selected activity must start at a time greater than x.

eg : start = [1, 3, 0, 5, 8, 5] , end = [2, 4, 6, 7, 9, 9] , O/P - 4
Explanation: One possible selection is activities {0, 1, 3, 4} with time intervals (1, 2), (3, 4), (5, 7), and (8, 9). Each activity starts after the previous one finishes, so a total of 4 activities can be performed.
'''

'''
Intution : Whenever there is kind of interval problem and you need to find the maximum task -> always think of sorting the end time
because if we choose the work which is ending first then only we can choose more work.
'''
class Solution:
    def activitySelection(self, start: list[int], finish: list[int]) -> int:
        #code here
        n = len(start)
        activity = []
        for i in range(n):
            activity.append([start[i],finish[i]])
        
        activity.sort(key = lambda x : x[1])
        
        i = 1
        end_time = activity[0][1]
        total_activity = 1
        while i<n:
            if activity[i][0]>end_time:
                total_activity+=1
                end_time = activity[i][1]
            
            i+=1
        
        return total_activity

s = Solution()
print(s.activitySelection([1, 3, 0, 5, 8, 5],[2, 4, 6, 7, 9, 9]))