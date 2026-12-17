class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereq = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            prereq[crs].append(pre)
        # {0: [], 1: [0], 2: []}
        # {0: [1], 1: [2], 2: [0]}
        output = []
        visited = set()
        cycle = set()
        def dfs(crs: int):
            if crs in cycle:
                return False
            if crs in visited:
                return True
            cycle.add(crs)
            for pre in prereq[crs]:
                if not dfs(pre):
                    return False
            output.append(crs)
            visited.add(crs)
            cycle.remove(crs)
            return True
        for crs in prereq.keys():
            if not dfs(crs):
                return []
        return output