class Solution:
    def kthCharacter(self, k: int) -> str:
        res="a"
        og="a"
        count=0
        while len(res)<=k:
            # print(f"Current res {res} ",len(res))
            temp=""
            if len(res)!=k:
                for i in og:
                    # print("looping on ",og)
                    temp+=chr(ord(i)+1)
                # print("Adding temp ",temp)
                og+=temp
                count+=1
            res+=og[len(temp):]
            # break
        return res[k-1]



        