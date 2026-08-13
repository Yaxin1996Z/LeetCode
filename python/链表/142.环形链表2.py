"""
142. 环形链表 II
给定一个链表的头节点 head，返回链表开始入环的第一个节点。如果链表无环，返回 null。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
from typing import Optional

from listnode import ListNode


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                break
        fast = head
        while fast is not slow:
            fast = fast.next
            slow = slow.next
        return slow


if __name__ == "__main__":
    solution = Solution()

    head = ListNode(3)
    node = head
    node.next = ListNode(2)
    node = node.next
    node.next = ListNode(0)
    node = node.next
    node.next = ListNode(-4)
    node = node.next
    node.next = head.next
    print(solution.detectCycle(head).val)

    head = ListNode(1)
    node = head
    node.next = ListNode(2)
    node.next = head

    solution = Solution()
    print(solution.detectCycle(head).val)
