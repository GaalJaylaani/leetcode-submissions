class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for course, prerequisites in prerequisites:
            graph[prerequisites].append(course)
        state = [0] * numCourses

        def dfs(course):
            state[course] = 1
            for next_course in graph[course]:
                if state[next_course] == 1:
                    return False
                if state[next_course] == 0 and not dfs(next_course):
                    return False
            state[course] = 2
            return True
        
        for course in range(numCourses):
            if state[course] == 0 and not dfs(course):
                return False
        return True