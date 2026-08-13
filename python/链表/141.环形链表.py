"""
141. 环形链表
给你一个链表的头节点 head，判断链表中是否有环。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
from typing import Optional

from listnode import ListNode


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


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
    print(solution.hasCycle(head))

    head = ListNode(1)
    node = head
    node.next = ListNode(2)
    
    solution = Solution()
    print(solution.hasCycle(head))