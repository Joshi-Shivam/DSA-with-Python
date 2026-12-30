class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        hash1={}
        hash2={}
        for i in nums1:
            if i in hash1:
                hash1[i]+=1
            else:
                hash1[i]=1
        for i in nums2:
            if i in hash2:
                hash2[i]+=1
            else:
                hash2[i]=1
        res={}
        for i in hash1:
            if i in hash2:
                res[i]=1
        count=0
        for i in hash1:
            if count==(len(nums1)//2):
                break
            if i not in res:
                print
                res[i]=1
                count+=1
        count=0
        for i in hash2:
            if count==len(nums2)//2:
                break
            else:
                if i not in res:
                    res[i]=1
                    count+=1
        if len(res)>len(nums1):
            return len(nums1)
        else:
            return len(res)

        
        