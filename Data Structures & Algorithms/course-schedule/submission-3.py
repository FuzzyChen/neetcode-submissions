class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        # course : {0:[1,2]}
        visited = set ()
        def dfs(crs): #bool
            if crs in visited:
                return False
            if preMap[crs] == []:
                return True
            visited.add(crs)
            for c in preMap[crs]:
                if not dfs(c):
                    return False
            visited.remove(crs)
            preMap[crs] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False 
        return True 
        