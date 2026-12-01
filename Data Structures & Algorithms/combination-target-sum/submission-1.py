class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not target:
            return []
        res = []
        def backtrack(start,curArr):
            if sum(curArr) == target:
                res.append(curArr.copy())
            elif sum(curArr) > target:
                return
            else:
                for i in range(start,len(nums)):
                    curArr.append(nums[i])
                    backtrack(i,curArr)
                    curArr.pop()
        backtrack(0,[])
        return res