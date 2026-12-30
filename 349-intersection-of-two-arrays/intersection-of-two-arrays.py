class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        dic={}
        new=[]
        for i in nums1:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        for i in nums2:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        for i in dic.keys():
            if dic[i]>=2:
                if (i in nums1) and (i in nums2):
                    new.append(i)
        return new