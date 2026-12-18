from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []

        freq_map = Counter(nums)

        bucket = [[] for _ in range(len(nums) + 1)]

        for key in freq_map:
            bucket[freq_map[key]].append(key)

        # for i in range(k):
        #     if i == k:
        
        for nums in reversed(bucket):
            for num in nums:
                res.append(num)
                if len(res) == k:
                    return res