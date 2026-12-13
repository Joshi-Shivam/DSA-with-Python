class Solution:
    def kthCharacter(self, k: int) -> str:
        res="a"
        og="a"
        count=0
        while len(res)<=k:
            temp=""
            if len(res)!=k:
                for i in og:
                    temp+=chr(ord(i)+1)
                og+=temp
                count+=1
            res+=og[len(temp):]
        return res[k-1]



        