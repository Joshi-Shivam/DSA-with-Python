class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        count=0
        for i in words:
            temp=""
            for j in range(len(i)):
                if j>=len(pref):
                    break
                if i[j]==pref[j]:
                    temp+=i[j]
                else:
                    break
            if temp==pref:
                count+=1
        return count
                

        