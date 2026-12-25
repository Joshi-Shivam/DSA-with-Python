class Solution:
    def decompressRLElist(self, nums: List[int]) -> List[int]:
        arr=[]
        count=0
        for i in nums:
            if count%2!=0:
                for j in range(temp):
                    arr.append(i)
            temp=i
            count+=1
        return arr

        