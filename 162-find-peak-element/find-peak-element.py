class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        hash={}
        for i in range(len(nums)):
            hash[nums[i]]=i
        for i in range(len(nums)):
            small=i
            for j in range(i,len(nums)):
                if nums[small]>nums[j]:
                    small=j
            nums[i],nums[small]=nums[small],nums[i]
        max=nums[-1]
        return hash[max]
        