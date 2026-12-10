class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash={}
        for i in range(len(nums)):
            hash[nums[i]]=i
        for i in operations:
            for j in range(len(i)):
                if j==1:
                    pass
                else:
                    if i[j] in hash:                               
                        nums[hash[i[j]]]=i[j+1]
                        hash[i[j+1]]=hash[i[j]]
        return nums
        




        