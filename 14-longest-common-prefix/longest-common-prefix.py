class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        hash={}
        for i in strs:
            res=""
            for j in i:
                res+=j                
                if res in hash:
                    hash[res]+=1
                else:
                    hash[res]=1
        print(hash)
        res=""
        for i in hash:
            if hash[i]==len(strs):
                res=i
        return res