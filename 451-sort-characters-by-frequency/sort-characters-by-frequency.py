class Solution:
    def frequencySort(self, s: str) -> str:
        arr=[]
        hash={}
        for i in s:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        for i in hash.values():
            arr.append(i)
        for i in range(len(arr)):
            max=i
            for j in range(i,len(arr)):
                if arr[j]>arr[max]:
                    max=j
            arr[i],arr[max]=arr[max],arr[i]
        new=""
        for i in arr:
            if len(new)==len(s):
                break
            for j in hash.keys():
                if hash[j]==i:
                    new+=j*i
                    hash[j]=-1
                    print(new)
        return new
        