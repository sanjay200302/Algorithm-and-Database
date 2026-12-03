class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c = 0 
        b = 0 
        for val in nums:
            if b == 0 :
                c = val 
            if val == c:
                b += 1 
            else:
                b -= 1  
        return c 