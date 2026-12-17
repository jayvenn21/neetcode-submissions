class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            prereq[crs].append(pre)
        output, visited, cycle = [], set(), set()
        def dfs(crs):
            if crs in visited:
                return True
            if crs in cycle:
                return False
            cycle.add(crs)
            for pre in prereq[crs]:
                if not dfs(pre):
                    return False
            visited.add(crs)
            output.append(crs)
            cycle.remove(crs)
            return True
        for crs in prereq.keys():
            if not dfs(crs):
                return False
        return True
        