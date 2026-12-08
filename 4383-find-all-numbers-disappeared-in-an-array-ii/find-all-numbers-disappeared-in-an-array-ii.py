class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        nums.sort()
        snums=set(nums)
        arr=[]
        temp=[]            
        for i in range(lower,upper+1):
            if i not in snums:
                temp.append(i)
            elif i in snums:
                if len(temp)==1:
                    temp.append(i-1)
                    arr.append(temp)
                    temp=[]
                elif len(temp)==0:
                    pass
                else:
                    arr.append([temp[0],temp[-1]])
                    temp=[]
        if len(temp)>=2:
            arr.append([temp[0],temp[-1]])
        elif len(temp)==1:
            arr.append([temp[0],temp[-1]])
        return arr   

        