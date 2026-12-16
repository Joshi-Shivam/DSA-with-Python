class Solution:
    def reverseWords(self, s: str) -> str:
        arr=[]
        hash={}
        temp=""
        for i in s:
            if i==" ":
                if temp==" " or temp=="":
                    pass
                else:
                    hash[temp]=0
                    temp=""
            else:
                temp+=i
        if temp!="" or temp!=" ":
            hash[temp]=0
        main={}
        for i in hash.keys():
            if i==" " :
                pass
            elif i=="":
                pass
            else:
                main[i]=0
        print(main)
        i=0
        word=""
        res=[]
        while i<len(s):
            if s[i]==" ":
                if word in main:
                    res.append(word)
                    word=""
            else:
                word+=s[i]
            i+=1
        print(res)
        if len(temp)>=1:
            res.append(temp)
        ans=""
        for i in range(len(res)-1,-1,-1):
            ans+=res[i]
            ans+=" "
        return ans[:-1]
        

        