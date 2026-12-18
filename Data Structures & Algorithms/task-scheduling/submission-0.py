from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        freq_map = Counter(tasks)

        # # freq, len problem since can move around
        # cycles = len(tasks)

        # for key, val in freq_map.items():

        # return cycles

        max_heap = [ -count for count in freq_map.values() ]
        heapq.heapify(max_heap)

        cycles = 0
        q = deque()

        while max_heap or q:
            cycles += 1

            if not max_heap: # if nothing ready
                cycles = q[0][1] # earliest cooldown (in cycles) ending

            else:
                count = 1 + heapq.heappop(max_heap) # 1 + most freq remaining task
                if count: # if count != 0
                    q.append([count, cycles + n]) # task is now cooling until cycle = cycles + n
            if q and q[0][1] == cycles: # push to remaining tasks when time/cycle is right
                heapq.heappush(max_heap, q.popleft()[0])
        
        return cycles
