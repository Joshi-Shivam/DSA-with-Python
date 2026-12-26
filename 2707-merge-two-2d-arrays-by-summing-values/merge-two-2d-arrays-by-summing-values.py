class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        hash={}
        for i in nums1:
            for j in range(len(i)):
                hash[i[j]]=i[j+1]
                break
        print(hash)
        for i in nums2:
            for j in range(len(i)):
                if i[j] in hash:
                    hash[i[j]]=hash[i[j]]+i[j+1]
                    break
                else:
                    hash[i[j]]=i[j+1]
                    break
        arr=[]
        for i in hash:
            arr.append([i,hash[i]])        
        arr.sort()
        return arr
        