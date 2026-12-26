class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        hash={}
        for i in items1:
            for j in range(len(i)):
                hash[i[j]]=i[j+1]
                break
        for i in items2:
            for j in range(len(i)):
                if i[j] in hash:
                    hash[i[j]]=hash[i[j]]+i[j+1]
                    break
                else:
                    hash[i[j]]=i[j+1]
                    break
        temp=[]
        for i in hash:
            temp.append([i,hash[i]])
        idx=0
        for i in range(len(temp)):
            small=i
            for j in range(i,len(temp)):
                if (temp[small][0])>(temp[j][0]):
                    print(f"i is {temp[i]} {temp[i][0]} j is {temp[j]} {temp[j][0]}")
                    small=j
            temp[i],temp[small]=temp[small],temp[i]
        return temp       
            


                
        