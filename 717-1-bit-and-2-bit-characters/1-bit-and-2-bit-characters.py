class Solution:
    def isOneBitCharacter(self, bits: list[int]) -> bool:
        i,j=0,1
        temp=[]
        while i<len(bits):
            if bits[i]==1:
                temp.append([bits[i],bits[j]])
                i+=2
                j+=2
            elif bits[i]==0:
                temp.append([bits[i]])
                i+=1
                j+=1
        if temp[-1]==[0]:
            return True
        else:
            return False

        