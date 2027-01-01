class Solution:
    def similarPairs(self, words: list[str]) -> int:
        count=0
        for i in range(len(words)):
            hash=set()
            for k in words[i]:
                hash.add(k)           
            for j in range(len(words)):
                temp=set()
                if i!=j:
                    for s in words[j]:
                        temp.add(s)
                if hash==temp:
                    count+=1
        return count//2




        