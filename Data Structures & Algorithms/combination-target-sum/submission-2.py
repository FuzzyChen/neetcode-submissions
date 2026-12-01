class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not target:
            return []
        res = []
        def backtrack(start,curArr,remain):
            if remain == 0:
                res.append(curArr.copy())
            elif remain < 0:
                return
            else:
                for i in range(start,len(nums)):
                    curArr.append(nums[i])
                    backtrack(i,curArr,remain-nums[i])
                    curArr.pop()
        backtrack(0,[],target)
        return res