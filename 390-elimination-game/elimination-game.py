class Solution:
    def lastRemaining(self, n: int) -> int:
        # if n==1:
        #     return 1
        # elif n==2:
        #     return 2
        # else:
        #     i=0
        #     temp=[]
        #     arr=[]
        #     for k in range(1,n+1):
        #         arr.append(k)
        #     # print(arr)
        # while  True:
        #     # print(f"Current arr {arr}")
        #     # print(f"Current idx is {i} and temp is{temp} ")
        #     if len(arr)==1:
        #         return arr[0]
        #     else:             
        #         if (i%2)==1:
        #             # print(f"Enter alternate codn {i}")
        #             temp.append(arr[i])                    
        #         if i==len(arr)-1:
        #             # print(f"Enter deadend condn {i}")
        #             temp.reverse()
        #             arr=temp
        #             i=0                    
        #             temp=[]
        #         else:
        #             i+=1
        if n==1:
            return 1
        elif n==2:
            return 2
        else:
            i=0
            temp=[]
            arr=range(1,n+1)          # was: arr=[] + the for loop that appended
        while True:
            if len(arr)==1:
                return arr[0]
            else:
                arr=arr[1::2][::-1]   # replaces everything below

                # your original logic, now done by the line above:
                # if (i%2)==1:
                #     temp.append(arr[i])
                # if i==len(arr)-1:
                #     temp.reverse()
                #     arr=temp
                #     i=0
                #     temp=[]
                # else:
                #     i+=1            
                
        
        