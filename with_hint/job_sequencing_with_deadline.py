'''
Agar kisi job ki deadline d hai, to wo slot 1 se d ke beech kahin bhi ho sakti hai. Matlab agar tumne deadline ≤ d wali jobs select ki hain, to unki count d se zyada nahi ho sakti, warna kuch jobs ko slot hi nahi milega.

Idea 

1. Jobs ko deadline ke hisaab se ascending sort karo (chhoti deadline pehle).
2. Ek min heap rakho jisme select ki hui jobs ke profit hain.
3. Har job ko pehle heap me daal do.
4. Ab check karo: heap ka size > current deadline hai?
Haan: matlab itni jobs fit nahi ho sakti. Heap me se sabse kam profit wali job nikaal do (min heap ka top hamesha sabse chhota hota hai).
Nahi: sab theek hai, aage badho.
5. End me heap me jo bacha, wahi final selected jobs hain.


'''

import heapq

class Solution:
    def jobSequencing(self, deadline, profit):
        # code here
        jobs = sorted(zip(deadline,profit))
        min_heap = []
        
        for d,p in jobs:
            heapq.heappush(min_heap,p)
            if len(min_heap) > d:
                heapq.heappop(min_heap)
        
        return [len(min_heap), sum(min_heap)]


# TLE Code

class Solution:
    def jobSequencing(self, deadline, profit):
        # code here
        n = len(deadline)
        jobs=[]
        for i in range(n):
            jobs.append([profit[i],deadline[i]])
        
        jobs.sort(key = lambda x:x[0], reverse=True)
        count = 0
        count_profit = 0
        max_deadline=max(deadline)
        slot = [-1]*max_deadline
        for i,job in enumerate(jobs):
            deadline_job = job[1]-1
            if slot[deadline_job]!=-1:
                while deadline_job>=0 and slot[deadline_job]!=-1:
                    deadline_job-=1
                if deadline_job>=0:
                    slot[deadline_job]=i
                    count+=1
                    count_profit += job[0]
            else:
                
                slot[deadline_job]=i
                count+=1
                count_profit += job[0]
        return [count,count_profit]