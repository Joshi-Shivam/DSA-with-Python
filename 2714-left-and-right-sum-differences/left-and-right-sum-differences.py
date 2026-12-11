class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left=[]
        right=[]
        asum=sum(nums)
        res=0
        for i in nums:
            left.append(res)
            res+=i
        for i in nums:
            asum-=i
            right.append(asum)
        arr=[]
        for i in range(len(left)):
            arr.append(abs(left[i] - right[i]))
        return arr


        