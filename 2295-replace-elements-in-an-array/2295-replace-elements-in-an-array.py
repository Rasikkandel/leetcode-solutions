class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_of = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            i = index_of.pop(old)   # find where `old` lives
            nums[i] = new           # replace it in the array
            index_of[new] = i       # `new` now lives at that index

        return nums
        

 
