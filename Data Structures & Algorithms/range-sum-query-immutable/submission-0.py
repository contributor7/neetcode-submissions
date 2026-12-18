class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        # print(self.nums)
        total = 0
        n = len(self.nums)
        if left <= right and right <= n + 1:
            total = sum(self.nums[left:right + 1])
        return total

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)