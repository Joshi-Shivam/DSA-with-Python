class Solution:
    def digitCount(self, num: str) -> bool:
        hash={}
        for i in range(len(num)):
            hash[i]=int(num[i])           
        print(hash)        
        for i in num:
            count=0
            for j in num:
                if i==j:
                    count+=1
            print(f"{i} count is {count}")
            if int(i) in hash:
                if hash[int(i)]!=count:
                    return False
            elif int(i) not in hash:
                return False
        return True

                
                

            
        