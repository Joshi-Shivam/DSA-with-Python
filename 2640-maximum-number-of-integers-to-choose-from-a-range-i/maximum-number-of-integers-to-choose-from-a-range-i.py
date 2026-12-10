class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        hash={}
        count=0
        sum=0
        for i in banned:
            hash[i]=0
        for i in range(1,n+1):
            if sum<=maxSum:
                if i not in hash:
                    sum+=i
                    count+=1
        if sum>maxSum:
            count-=1
        return count


        