"""
236. 二叉树的最近公共祖先
    给定一个二叉树，找到该树中两个指定节点 p 和 q 的最近公共祖先。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(node: TreeNode):
            if not node:
                return None
            if node == p or node == q:
                return node
            left = dfs(node.left)
            right = dfs(node.right)

            if not left and not right:
                return None    # 左子树也没有找到，右子树也没有找到
            if not left:
                return right
            if not right:
                return left
            return node
        return dfs(root)


def build_tree(values, p_val, q_val):
    """根据层序列表构建二叉树，返回 (root, p_node, q_node)"""
    from collections import deque
    if not values:
        return None, None, None
    root = TreeNode(values[0])
    p_node = root if values[0] == p_val else None
    q_node = root if values[0] == q_val else None
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
            if values[i] == p_val:
                p_node = node.left
            if values[i] == q_val:
                q_node = node.left
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
            if values[i] == p_val:
                p_node = node.right
            if values[i] == q_val:
                q_node = node.right
        i += 1
    return root, p_node, q_node


if __name__ == "__main__":
    sol = Solution()

    # 测试 1: root = [3,5,1,6,2,0,8,None,None,7,4], p=5, q=1 → 3
    vals1 = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
    root1, p1, q1 = build_tree(vals1, 5, 1)
    r1 = sol.lowestCommonAncestor(root1, p1, q1)
    print(f"测试1: {r1.val if r1 else None}")
    assert r1 and r1.val == 3, f"期望 3，得到 {r1.val if r1 else None}"

    # 测试 2: p=5, q=4 → 5
    root2, p2, q2 = build_tree(vals1, 5, 4)
    r2 = sol.lowestCommonAncestor(root2, p2, q2)
    print(f"测试2: {r2.val if r2 else None}")
    assert r2 and r2.val == 5, f"期望 5，得到 {r2.val if r2 else None}"

    # 测试 3: root = [1,2], p=1, q=2 → 1
    root3, p3, q3 = build_tree([1, 2], 1, 2)
    r3 = sol.lowestCommonAncestor(root3, p3, q3)
    print(f"测试3: {r3.val if r3 else None}")
    assert r3 and r3.val == 1, f"期望 1，得到 {r3.val if r3 else None}"

    print("[OK] 所有测试通过！")
