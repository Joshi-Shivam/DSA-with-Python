class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        hash={}
        for i in nums:
            if i%2==0:
                if i in hash:
                    hash[i]+=1
                else:
                    hash[i]=1
        max=0
        arr=[]
        if len(hash)==0:
            return -1
        else:
            for i in hash.values():
                if i>max:
                    max=i
            for i in hash.keys():
                if hash[i]==max:
                    arr.append(i)
            return min(arr)
                
                

        