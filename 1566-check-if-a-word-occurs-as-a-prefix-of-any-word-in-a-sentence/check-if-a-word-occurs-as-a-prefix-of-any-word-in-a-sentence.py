class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        hash={}
        temp=""
        idx=1
        for i in sentence:
            print(f"Current temp is ",temp)
            if i==" ":
                print(f"Found space ")
                if temp in hash:
                    if hash[temp]>idx:
                        hash[temp]=idx
                        temp=""
                        idx+=1
                    else:
                        temp=""
                        idx+=1
                else:
                    hash[temp]=idx
                    idx+=1
                    temp=""
            else:
                temp+=i
        if temp in hash:
            if hash[temp]>idx:
                    hash[temp]=idx
        else:
            hash[temp]=idx
        print(hash)
        for i in hash:
            print(f"{i[:len(searchWord)+1]}")
            if i[0:len(searchWord)]==searchWord:
                return hash[i]
        return -1
            
        