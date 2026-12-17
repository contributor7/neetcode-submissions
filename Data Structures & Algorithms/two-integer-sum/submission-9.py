from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        defdict = defaultdict()

        for indx, val in enumerate(nums):
            if val in defdict:
                return [defdict[val], indx]
            defdict[target - val] = indx
        
        return 0