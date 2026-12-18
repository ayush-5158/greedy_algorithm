class Solution:
    def minPlatform(self, arr: list[int], dep: list[int]) -> int:
        # code here
        n = len(arr)
        arr.sort()
        dep.sort()
        
        count = 0
        platform = 1
        i = j = 0
        
        while i<n and j<n:
            if arr[i]<=dep[j]:
                i+=1
                count+=1
            
            else:
                j+=1
                count-=1
            
            platform = max(platform,count)
            
        return platform
        