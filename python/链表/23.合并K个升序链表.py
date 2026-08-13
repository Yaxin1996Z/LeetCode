"""
23. 合并 K 个升序链表
给你一个链表数组，每个链表都已经按升序排列。
请你将所有链表合并到一个升序链表中，返回合并后的链表。
"""

from listnode import ListNode
from typing import List, Optional
import heapq

ListNode.__lt__ = lambda a,b : a.val < b.val

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode(0)
        cur_node = dummy
        heap = []
        for node in lists:
            if node:
                heapq.heappush(heap, node)

        while heap: 
            node = heapq.heappop(heap)
            cur_node.next = node
            cur_node = cur_node.next
            
            if node.next:
                heapq.heappush(heap, node.next)
        return dummy.next
            
        

def build_list(values: List[int]) -> Optional[ListNode]:
    """辅助函数：从列表构建链表"""
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_array(head: Optional[ListNode]) -> List[int]:
    """辅助函数：将链表转为列表，方便验证"""
    res = []
    cur = head
    while cur:
        res.append(cur.val)
        cur = cur.next
    return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    lists1 = [
        build_list([1, 4, 5]),
        build_list([1, 3, 4]),
        build_list([2, 6]),
    ]
    result1 = sol.mergeKLists(lists1)
    arr1 = list_to_array(result1)
    expected1 = [1, 1, 2, 3, 4, 4, 5, 6]
    print(f"测试1: {arr1}（期望: {expected1}）")
    assert arr1 == expected1, f"期望 {expected1}，得到 {arr1}"

    # 测试用例 2 — 空数组
    result2 = sol.mergeKLists([])
    arr2 = list_to_array(result2)
    print(f"测试2（空数组）: {arr2}（期望: []）")
    assert arr2 == [], f"期望 []，得到 {arr2}"

    # 测试用例 3 — 包含空链表
    lists3 = [None, build_list([1])]
    result3 = sol.mergeKLists(lists3)
    arr3 = list_to_array(result3)
    expected3 = [1]
    print(f"测试3（含空链表）: {arr3}（期望: {expected3}）")
    assert arr3 == expected3, f"期望 {expected3}，得到 {arr3}"

    # 测试用例 4 — 只有一个链表
    lists4 = [build_list([1, 2, 3, 4, 5])]
    result4 = sol.mergeKLists(lists4)
    arr4 = list_to_array(result4)
    expected4 = [1, 2, 3, 4, 5]
    print(f"测试4（单链表）: {arr4}（期望: {expected4}）")
    assert arr4 == expected4, f"期望 {expected4}，得到 {arr4}"

    print("\n所有测试通过！")
