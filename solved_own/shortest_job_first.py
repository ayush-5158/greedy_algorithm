class Solution:
    def solve(self, bt):
        # code here
        bt.sort()
        tt = 0
        ct = 0
        for i in range(len(bt)):
            tt += ct
            ct += bt[i]
            
        return tt//len(bt)
        