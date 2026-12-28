class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        hash={}
        for i in range(len(nums)):
            hash[nums[i]]=i
        nums.sort()
        max=nums[-1]
        return hash[max]
        