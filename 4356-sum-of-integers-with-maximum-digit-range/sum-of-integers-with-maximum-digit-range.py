class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        key=[]
        value=[]
        for i in nums:
            temp1=i
            temp2=i
            small=10
            big=0
            while i>0:
                if (i%10)>big:
                    big=i%10
                i=i//10
            while temp2>0:
                if (temp2%10)<small:
                    small=temp2%10
                temp2=temp2//10
            key.append(temp1)
            value.append(big-small)
        print(key,value)
        max=0
        for i in value:
            if i>max:
                max=i
        print("Max is ",max)
        res=0
        for i in range(len(value)):
            if value[i]==max:
                res+=key[i]
        return res

            

                

                

        