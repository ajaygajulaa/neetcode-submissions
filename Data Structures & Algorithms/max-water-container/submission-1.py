class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxi = 0
        l=0 
        r = len(heights)-1
        while l<r:
            mini= min(heights[l],heights[r])
            distance = r - l
            water = mini*distance
            maxi = max(maxi, water)
            if heights[l]<heights[r]:
                l = l+1
            else:
                r= r-1
        return maxi


            
        