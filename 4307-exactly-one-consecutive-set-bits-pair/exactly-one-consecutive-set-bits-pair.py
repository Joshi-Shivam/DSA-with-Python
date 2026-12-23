class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        arr=[]
        while n>0:
            arr.append(n%2)
            n=n//2
        i=0
        j=1
        count=0
        while j<len(arr):
            if arr[i]==1 and arr[j]==1:
                count+=1
            i+=1
            j+=1
        print(count)
        if count==1:
            return True
        else:
            return False
        