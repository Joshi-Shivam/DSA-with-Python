class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        hash={}
        for i in range(len(nums)):
            if nums[i]==key:
                for i in range(i-k,i+k+1):
                    hash[i]=0
        arr=[]
        for i in hash:
            if i>=0 and i<len(nums):
                arr.append(i)
        return arr



        