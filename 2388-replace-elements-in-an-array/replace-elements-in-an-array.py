class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash={}
        # for i in operations:
        #     count=0
        #     for j in range(len(i)):
        #         if count==0 or count%2==0:
        #             hash[i[j]]=i[j+1]
        #             count+=1
        #         else:
        #             continue
        # print(hash)
        # for i in range(len(nums)):
        #     print("Cureent nums ",nums)
        #     if nums[i] in hash:
        #         print(f"{nums[i]} changes to {hash[nums[i]]}")
        #         nums[i]=hash[nums[i]]
        # print(nums)
        for i in range(len(nums)):
            hash[nums[i]]=i
        print(hash)
        for i in operations:
            for j in range(len(i)):
                if j==1:
                    pass
                else:
                    print(i[j])
                    if i[j] in hash:                               
                        nums[hash[i[j]]]=i[j+1]
                        hash[i[j+1]]=hash[i[j]]
  
        return nums
        




        