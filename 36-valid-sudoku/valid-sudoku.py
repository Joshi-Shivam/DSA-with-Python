class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        flag=True
        for i in board:
            hash={}
            for j in i:
                if j==".":
                    continue
                else:
                    if j not in hash:
                        hash[j]=0
                        flag=True
                    elif j in hash:
                        flag=False
                        return False
        count=0
        row=0
        col=0
        print("Codn 1 true")
        hash={}
        while count<=80:
            if board[row][col]!=".":
                if board[row][col] not in hash:
                    hash[board[row][col]]=0
                elif board[row][col] in hash:
                    flag=False
                    return False
            row+=1
            count+=1
            if row%8==0:
                if board[row][col]!=".":
                    if board[row][col] not in hash:
                        hash[board[row][col]]=0
                    elif board[row][col] in hash:
                        flag=False
                        return False
                hash={}
                row=0
                col+=1
                count+=1
        print("Codn 2 true")
        box=[]
        row=0
        temp=[]
        while row<=8:
            for k in range(3):
                if board[row][k]==".":
                    continue
                else:
                    temp.append(board[row][k])
            if (row+1)%3==0:
                # print("Adding ",temp)
                box.append(temp)
                temp=[]
            row+=1
        row=0
        temp=[]
        while row<=8:
            for k in range(3,6):
                if board[row][k]==".":
                    continue
                else:
                    temp.append(board[row][k])
            if (row+1)%3==0:
                box.append(temp)
                temp=[]
            row+=1

        row=0
        temp=[]
        while row<=8:
            for k in range(6,9):
                if board[row][k]==".":
                    continue
                else:
                    temp.append(board[row][k])
            if (row+1)%3==0:
                # print("Adding ",temp)
                box.append(temp)
                temp=[]
            row+=1
        print(box)
        for i in box:
            hash={}
            for j in i:
                if j not in hash:
                    hash[j]=0
                    flag=True
                elif j in hash:
                    flag=False
                    return False
        return True
                
        
            






        
                
        