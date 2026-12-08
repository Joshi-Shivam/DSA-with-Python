class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        arr=[]
        hash={}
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

        