class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
       hash={}
       for c,i in enumerate(nums,start=0):
        if i in hash:
            if c-hash[i]<=k:
                return True
            else:
                hash[i]=c
        else:
            hash[i]=c
       return False

        