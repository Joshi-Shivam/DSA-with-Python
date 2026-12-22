class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        if len(s)<k:
            return 0
        hash={}
        for i in s:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        count=0
        min=10000
        print(hash)
        while len(hash)>k:
            for i in hash:
                if hash[i]<min:
                    min=hash[i]
                    temp=i
            print(f"Current min is {temp} with val {min}")
            count+=hash[temp]
            print("deleting ",i)
            del hash[temp]
            min=10000
        return count


        