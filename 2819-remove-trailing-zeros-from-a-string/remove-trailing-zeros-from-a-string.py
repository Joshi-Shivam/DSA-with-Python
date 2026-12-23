class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        new=""
        final=0
        for i in range(len(num)-1,-1,-1):
            if num[i]!="0":
                final=i
                break
        print(final)
        for i in range(final+1):            
            new+=num[i]
        print(new)
        return new