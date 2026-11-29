class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        hash={}
        for i in candyType:
            hash[i]=1
        print(hash)
        max=len(candyType)/2
        if len(hash)==1:
            return 1
        else:
            if len(hash)<max:
                return len(hash)
            else:
                return int(max)
        
        