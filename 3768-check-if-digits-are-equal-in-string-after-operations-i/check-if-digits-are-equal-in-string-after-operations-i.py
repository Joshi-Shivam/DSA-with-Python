class Solution:
    def hasSameDigits(self, s: str) -> bool:
        temp=""
        i=0
        j=1
        while len(s)!=2:          
            num=(int(s[i])+int(s[j]))%10
            temp+=str(num)
            i+=1
            j+=1
            if j==len(s)-1:
                num=(int(s[i])+int(s[j]))%10
                temp+=str(num)
                s=temp
                i=0
                j=1
                num=""
                temp=""
            
        if s[0]==s[-1]:
            return True
        else:
            return False

        