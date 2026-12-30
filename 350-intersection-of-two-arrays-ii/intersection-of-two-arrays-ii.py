class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        arr=[]
        hash={}
        for i in nums1:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        for j in nums2:
            try:
                if hash[j]>0:
                    arr.append(j)
                    hash[j]-=1
            except KeyError:
                continue
        return arr
        