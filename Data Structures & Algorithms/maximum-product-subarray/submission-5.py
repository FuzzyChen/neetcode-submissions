class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # neg value 
        # record curMax and curMin as well for neg value 
        res = nums[0]
        curMax, curMin = 1,1
        for num in nums:
            tmp = num * curMax
            curMax = max(num,curMin*num, tmp)
            curMin = min(num,curMin*num, tmp)
            res = max(res,curMax)
        return res