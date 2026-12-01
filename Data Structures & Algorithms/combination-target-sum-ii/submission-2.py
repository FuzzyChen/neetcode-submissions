class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        if not target:
            return []
        res = []
        candidates.sort()
        def backtrack(start,track,remain):
            if remain == 0:
                res.append(track.copy())
            if remain < 0:
                return
            for i in range(start,len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                track.append(candidates[i])
                backtrack(i+1,track,remain-candidates[i])
                track.pop()
        backtrack(0,[],target)
        return res