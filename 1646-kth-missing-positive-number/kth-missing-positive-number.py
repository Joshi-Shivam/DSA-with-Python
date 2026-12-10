class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        hash=set(arr)
        count=0
        i=1
        while True:
            print(f"Current i ",i)
            if count==k:
 
                break
            else:
                if i not in hash:
                    count+=1
            i+=1
        return i-1

        