class Solution:
    def similarPairs(self, words: list[str]) -> int:
        count=0
        for i in range(len(words)):
            hash={}
            for k in words[i]:
                if k in hash:
                    hash[k]+=1
                else:
                    hash[k]=1            
            for j in range(len(words)):
                temp={}
                if i!=j:
                    # print(f"{words[i]} and {words[j]}")
                    for s in words[j]:
                        if s in temp:
                            temp[s]+=1
                        else:
                            temp[s]=1
                # print(f"hash is {hash}")
                # print(f"temp is {temp}")
                if hash.keys()==temp.keys():
                    # print(f" match when \n{words[i]} and {words[j]}")
                    count+=1
        return count//2




        