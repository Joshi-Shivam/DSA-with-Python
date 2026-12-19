class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=""
        count=0
        while len(res)!=len(s):
            if count>=len(words):
                break
            print(f"Current res ",res)
            res+=words[count]
            count+=1
        print(res)
        if res==s:
            return True
        else:
            return False

        