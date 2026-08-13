"""
19. 删除链表的倒数第 N 个结点
给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional

from listnode import ListNode

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummp = ListNode(0)
        dummp.next = head
        first = dummp
        second = dummp
        for i in range(n):
            first = first.next
        while first.next:
            first = first.next
            second = second.next
        second.next = second.next.next
        return dummp.next

if __name__ == "__main__":
    head = ListNode(1)
    node = head
    node.next = ListNode(2)
    node = node.next
    node.next = ListNode(3)
    node = node.next
    node.next = ListNode(4)
    node = node.next
    node.next = ListNode(5)

    solution = Solution()
    res = solution.removeNthFromEnd(head, 5)
    while res:
        print(res.val, end=", ")
        res = res.next