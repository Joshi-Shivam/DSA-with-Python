class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        hash={}
        for i in s:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        try:
            return int((hash[letter]/len(s))*100)
        except KeyError:
            return 0
        