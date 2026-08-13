"""
138. 随机链表的复制

给你一个长度为 n 的链表，每个节点包含一个额外增加的随机指针 random，
该指针可以指向链表中的任何节点或空节点。

构造这个链表的深拷贝。深拷贝应该正好由 n 个全新节点组成，其中每个新节点的值
都设为其对应的原节点的值。新节点的 next 指针和 random 指针也都应指向复制链表
中的新节点，并使原链表和复制链表中的这些指针能够表示相同的链表状态。
复制链表中的指针都不应指向原链表中的节点。

示例 1：
输入：head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
输出：[[7,null],[13,0],[11,4],[10,2],[1,0]]

示例 2：
输入：head = [[1,1],[2,1]]
输出：[[1,1],[2,1]]

示例 3：
输入：head = [[3,null],[3,0],[3,null]]
输出：[[3,null],[3,0],[3,null]]

提示：
- 0 <= n <= 1000
- -10^4 <= Node.val <= 10^4
- Node.random 指向链表中的节点或 null

进阶：你可以使用 O(1) 额外空间（除了递归调用栈空间）解决这个问题吗？
"""

from typing import Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        node = head
        while node:
            copy_node = Node(node.val, node.next)
            node.next = copy_node
            node = copy_node.next
        
        node = head
        while node:
            if node.random:
                node.next.random = node.random.next
            node = node.next.next
        
        node = head
        copy_head = head.next
        while node:
            copy_node = node.next
            node.next = copy_node.next
            node = copy_node.next
            if node:
                copy_node.next = node.next
        return copy_head

def build_list(arr: list[list]) -> Optional[Node]:
    """根据 [[val, random_index], ...] 构建带随机指针的链表"""
    if not arr:
        return None
    nodes = [Node(x[0]) for x in arr]
    for i, node in enumerate(nodes):
        node.next = nodes[i + 1] if i + 1 < len(nodes) else None
        random_idx = arr[i][1]
        node.random = nodes[random_idx] if random_idx is not None else None
    return nodes[0]


def list_to_array(head: Optional[Node]) -> list:
    """将链表转换回 [[val, random_index], ...] 格式（random 用节点索引表示）"""
    if not head:
        return []
    nodes = []
    cur = head
    while cur:
        nodes.append(cur)
        cur = cur.next
    # 建立原节点到索引的映射（用于 deep copy 后的 random 索引还原）
    # 注意：这里需要原链表的映射，但我们只有 copy 后的节点
    # 辅助函数，用于验证 copy 结果，需要传入原链表
    result = []
    for node in nodes:
        val = node.val
        if node.random is not None:
            random_idx = nodes.index(node.random)
        else:
            random_idx = None
        result.append([val, random_idx])
    return result


def verify_copy(original: Optional[Node], copied: Optional[Node]) -> bool:
    """验证深拷贝是否符合要求：值相同、结构相同、且没有指向原链表的节点"""
    if not original and not copied:
        return True
    if not original or not copied:
        return False

    # 收集原链表和新链表的所有节点
    orig_nodes, copy_nodes = [], []
    o, c = original, copied
    while o and c:
        orig_nodes.append(o)
        copy_nodes.append(c)
        o = o.next
        c = c.next
    if o or c:  # 长度不一致
        return False

    # 验证每个节点的值和结构
    for o_node, c_node in zip(orig_nodes, copy_nodes):
        if o_node.val != c_node.val:
            return False
        # 验证 random 指向的索引位置一致
        o_rand_idx = orig_nodes.index(o_node.random) if o_node.random else None
        c_rand_idx = copy_nodes.index(c_node.random) if c_node.random else None
        if o_rand_idx != c_rand_idx:
            return False
        # 关键：copy 节点不能指向原链表节点
        if c_node in orig_nodes:
            return False
    return True


if __name__ == "__main__":
    solution = Solution()

    # 测试用例 1
    arr1 = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    head1 = build_list(arr1)
    copied1 = solution.copyRandomList(head1)
    assert verify_copy(head1, copied1), "测试用例 1 失败"
    print("测试用例 1 通过")

    # 测试用例 2
    arr2 = [[1, 1], [2, 1]]
    head2 = build_list(arr2)
    copied2 = solution.copyRandomList(head2)
    assert verify_copy(head2, copied2), "测试用例 2 失败"
    print("测试用例 2 通过")

    # 测试用例 3
    arr3 = [[3, None], [3, 0], [3, None]]
    head3 = build_list(arr3)
    copied3 = solution.copyRandomList(head3)
    assert verify_copy(head3, copied3), "测试用例 3 失败"
    print("测试用例 3 通过")

    # 测试用例 4：空链表
    head4 = build_list([])
    copied4 = solution.copyRandomList(head4)
    assert copied4 is None, "测试用例 4 失败"
    print("测试用例 4 通过")

    # 测试用例 5：单节点，random 指向自己
    arr5 = [[1, 0]]
    head5 = build_list(arr5)
    copied5 = solution.copyRandomList(head5)
    assert verify_copy(head5, copied5), "测试用例 5 失败"
    print("测试用例 5 通过")

    print("所有测试用例通过！")
