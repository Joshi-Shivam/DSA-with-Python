class Solution:
    def replaceDigits(self, s: str) -> str:
        new=""
        i=0
        j=1
        while j<len(s):
            if s[i].isalpha():
                new+=s[i]
                temp=i
                i+=1              
            elif s[j].isnumeric():
                res=int(s[j])
                new+=chr(ord(s[temp])+res)
                j+=1
            else:
                i+=1
                j+=1
                
        if len(new)!=len(s):
            new+=s[j-1]
            return new
            
        return new



        