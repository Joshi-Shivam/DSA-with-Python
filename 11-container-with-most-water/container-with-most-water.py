class Solution:
    def maxArea(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        max=0
        while l<r:
            if height[l]<height[r]:
                if height[l]*(r-l)>max:
                    max=height[l]*(r-l)
                l+=1
            else:
                if height[r]*(r-l)>max:
                    max=height[r]*(r-l)
                r-=1
            
        return max

        