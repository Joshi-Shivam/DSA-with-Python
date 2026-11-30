class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        num=""
        arr=[]
        i=0
        for i in s:
            if (ord(i) not in range(65,91)) and (ord(i) not in range(97,123)) and ord(i)!=32:
                print("found num ",i)
                num+=i
            elif i==" ":
                if num=="":
                    continue
                else:
                    print(f"Space append when {i} and num is {num} ")
                    arr.append(num)
                    num=""
        if num.isdigit():
            arr.append(num)
        i=0
        j=1
        print(arr)
        while j<len(arr):
            if int(arr[j])<=int(arr[i]):
                print(f"false when i is {arr[i]} and j is {arr[j]}")
                return False
            i+=1
            j+=1
        return True


        