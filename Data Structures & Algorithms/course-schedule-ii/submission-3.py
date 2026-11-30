class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
        state = [0] * numCourses
        res = []
        def dfs(course):
            state[course] = 1
            for next_course in graph[course]:
                if state[next_course] == 1:
                    return False
                if state[next_course] == 0 and not dfs(next_course):
                    return False
            state[course] = 2
            res.append(course)
            return True
        for course in range(numCourses):
            if state[course] == 0 and not dfs(course):
                return []
        res.reverse()
        return res