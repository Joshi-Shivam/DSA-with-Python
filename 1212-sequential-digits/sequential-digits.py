class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        arr=[]
        for n in range(1,10):
            num=n
            for k in range(n+1,10):
                num=num*10+k
                i=num
                if i>=low and i<=high:
                    flag=True
                    temp=i
                    res=0
                    count=0
                    while i>0:
                        if res==0 and count==0:
                            res+=i%10
                            count+=1
                        else:
                            if (i%10)+1==res:
                                res=i%10
                                flag=True
                                count+=1
                            else:                    
                                flag=False
                                break
                        i=i//10
                    if flag==True:
                        arr.append(temp)
        arr.sort()
        return arr

        