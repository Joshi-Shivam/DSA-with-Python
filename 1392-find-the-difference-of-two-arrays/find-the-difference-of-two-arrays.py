class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        hash1={}
        hash2={}
        temp1=[]
        temp2=[]
        for i in nums1:
            if i not in hash1:
                hash1[i]=0
        for i in nums2:
            if i not in hash2:
                hash2[i]=0
        ans=[]
        for i in hash1:
            if i not in hash2:
                temp1.append(i)

        for i in hash2:
            if i not in hash1:
                temp2.append(i)
        ans.append(temp1)
        ans.append(temp2)
        return ans
        