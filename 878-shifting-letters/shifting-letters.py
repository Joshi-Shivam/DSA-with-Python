class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        res=""
        i=len(s)-1
        total=0
        while i>=0:
            total+=shifts[i]
            if (ord(s[i])+total)>=26:
                rem=total%26
                print(f"current rem is {rem}\nchr is {chr(ord(s[i])+rem)}")
                if (ord(s[i])+rem)>122:
                    rem-=26
                res+=chr(ord(s[i])+rem)
                print(ord(s[i])+rem)
            else:
                print(f"current total is {total}\nchr is {chr(ord(s[i])+total)}")
                res+=chr(ord(s[i])+total)
            i-=1
        return res[::-1]

        