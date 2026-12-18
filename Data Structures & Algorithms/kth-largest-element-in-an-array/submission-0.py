import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # min heap

        heap = []

        for num in nums:
            heapq.heappush(heap, -num)
        
        # heap = [ -num for num in nums ]
        # heapq.heapify(heap)
        
        for i in range(k - 1):
            heapq.heappop(heap)
        
        return -heap[0]