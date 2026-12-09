class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        res = []
        combination = []

        candidates.sort()

        def backtrack(idx, target):

            if target == 0:
                res.append(combination[:])
                return
            
            if idx >= len(candidates) or target < 0:
                return

            combination.append(candidates[idx])
            backtrack(idx + 1, target - candidates[idx])
            combination.pop()

            while idx + 1 < len(candidates) and candidates[idx] == candidates[idx+1]:
                idx += 1
            
            backtrack(idx + 1, target)

        backtrack(0, target)

        return res
