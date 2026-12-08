class Solution:
    def sortSentence(self, s: str) -> str:
        s=s.replace(" ","")
        hash={}
        new=""
        for i in s:            
            if (i) in "123456789":
                hash[int(i)-1]=new
                new=""
            else:
                new+=i
        word=""
        count=0
        for i in hash.keys():
            word+=hash[count]
            word+=" "
            count+=1
        return word[0:-1]
        