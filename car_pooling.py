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