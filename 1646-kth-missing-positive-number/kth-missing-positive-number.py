class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        hash=set(arr)
        count=0
        i=1
        while True:
            if count==k: 
                return i-1
            else:
                if i not in hash:
                    count+=1
            i+=1
        

        