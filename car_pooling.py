class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        n = len(trips)
        trips.sort(key = lambda x : x[1])
        total = 0
        flag = [False for _ in range(n)]
        for i in range(n):
            for j in range(i):
                if trips[j][2]<=trips[i][1] and flag[j]==False:
                    total-=trips[j][0]
                    flag[j] = True
            total += trips[i][0]

            if total > capacity:
                return False

        return True


# TC nlogn
import heapq
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        n = len(trips)
        trips.sort(key = lambda x : x[1])
        total = 0
        heap = [] #[numOfPas,end]

        for i in range(n):
            while heap and heap[0][0] <= trips[i][1]:
                total-= heapq.heappop(heap)[1]

            total+=trips[i][0]
            if total > capacity:
                return False
                
            heapq.heappush(heap,[trips[i][2],trips[i][0]])
    
        return True