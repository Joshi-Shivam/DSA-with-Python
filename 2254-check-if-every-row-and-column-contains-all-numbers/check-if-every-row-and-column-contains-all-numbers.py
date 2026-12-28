class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        hash={}
        flag=True
        for i in matrix:
            for k in range(1,len(matrix)+1):
                hash[k]=1
            for j in i:
                if j in hash:
                    if hash[j]!=1:
                        flag=False
                        return False
                    else:
                        hash[j]-=1
        count=0
        row=0
        col=0
        hash={}
        while count<=(len(matrix)*len(matrix))-1:
            if count==(len(matrix)*len(matrix))-1:
                break
            print(f" row is {row} col is {col} {matrix[row][col]}\n count is {count}")
            if matrix[row][col] not in hash:
                hash[matrix[row][col]]=0
                row+=1
                count+=1
            else:
                flag=False
                return False
            if row%len(matrix)==0:
                row=0
                col+=1
                count+=1
                hash={}
                print(f" row is {row} col is {col} {matrix[row][col]}")
                if matrix[row][col] not in hash:
                    hash[matrix[row][col]]=0
                    row+=1
                else:
                    flag=False
                    return False
        if flag==True:
            return True
        else:
            return False
                

            

        