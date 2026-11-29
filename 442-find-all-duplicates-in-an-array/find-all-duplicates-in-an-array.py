class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        hash={}
        arr=[]
        for i in nums:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        print(hash)
        for i in hash:
            if hash[i]==2:
                arr.append(i)
        return arr
        