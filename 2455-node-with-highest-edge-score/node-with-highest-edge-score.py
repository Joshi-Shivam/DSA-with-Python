class Solution:
    def edgeScore(self, edges: list[int]) -> int:
        hash={}
        ans=len(edges)
        for i in range(len(edges)):
            if edges[i] in hash:
                hash[edges[i]]+=i
            else:
                hash[edges[i]]=i
        print(hash)
        temp=0
        for i in hash:
            if hash[i]>temp:
                temp=hash[i]
        for i in hash:
            if hash[i]==temp and i<ans:
                ans=i
        return ans
            