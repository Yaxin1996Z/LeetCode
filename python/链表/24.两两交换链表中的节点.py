"""
24. 两两交换链表中的节点
给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import List, Optional
from listnode import ListNode


class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        dummpy = ListNode(0)
        dummpy.next = head
        node = dummpy
        while node.next and node.next.next:
            tmp_node = node.next.next
            node.next.next, tmp_node.next = tmp_node.next, node.next
            node.next = tmp_node
            node = tmp_node.next
        return dummpy.next


if __name__ == "__main__":
    head = ListNode(1)
    node = head
    for i in range(2, 6):
        node.next = ListNode(i)
        node = node.next

    solution = Solution()
    res = solution.swapPairs(head)
    while res:
        print(res.val, end=", ")
        res = res.next