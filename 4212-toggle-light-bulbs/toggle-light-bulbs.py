class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hash={}
        for i in bulbs:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        arr=[]
        for i in hash:
            if hash[i]%2!=0:
                arr.append(i)
        arr.sort()
        return arr
        