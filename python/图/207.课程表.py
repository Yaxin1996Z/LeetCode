"""
207. 课程表（拓扑排序）
    你这个学期必须选修 numCourses 门课程，记为 0 到 numCourses-1。

    在选修某些课程之前需要一些先修课程。先修课程按数组 prerequisites 给出，
    其中 prerequisites[i] = [ai, bi] ，表示如果要学习 ai 则必须先学习 bi。

    请你判断是否可能完成所有课程的学习？如果可以，返回 True，否则返回 False。

    示例：
    numCourses = 2, prerequisites = [[1, 0]]  → True（先学0，再学1）
    numCourses = 2, prerequisites = [[1, 0], [0, 1]]  → False（成环了）
"""

from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for a, b in prerequisites:
            graph[b].append(a)   # b是a的前置课程。graph存了每个课程的后置课程
            indegree[a] += 1     # 记录节点入度

        queue = []    # 入度为0的节点列表
        for i in range(numCourses):
            if not indegree[i]:
                queue.append(i)

        while queue:
            node = queue.pop()
            numCourses -= 1
            for next in graph[node]:
                indegree[next] -= 1
                if indegree[next] == 0:
                    queue.append(next)
        return not numCourses

if __name__ == "__main__":
    sol = Solution()

    # 测试 1：基本可行
    r1 = sol.canFinish(2, [[1, 0]])
    print(f"测试1: {r1}")
    assert r1 == True

    # 测试 2：成环，不可行
    r2 = sol.canFinish(2, [[1, 0], [0, 1]])
    print(f"测试2: {r2}")
    assert r2 == False

    # 测试 3：无依赖
    r3 = sol.canFinish(3, [])
    print(f"测试3: {r3}")
    assert r3 == True

    # 测试 4：复杂 DAG
    r4 = sol.canFinish(4, [[1, 0], [2, 1], [3, 2]])
    print(f"测试4: {r4}")
    assert r4 == True

    # 测试 5：多个前置
    r5 = sol.canFinish(3, [[2, 0], [2, 1]])
    print(f"测试5: {r5}")
    assert r5 == True

    # 测试 6：环形依赖
    r6 = sol.canFinish(3, [[0, 1], [1, 2], [2, 0]])
    print(f"测试6: {r6}")
    assert r6 == False

    print("✅ 所有测试通过！")
