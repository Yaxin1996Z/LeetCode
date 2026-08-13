"""
234. 回文链表
给你一个单链表的头节点 head，请你判断该链表是否为回文链表。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
from typing import Optional

from listnode import ListNode

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        mid = self.midNode(head)
        tail = self.reverseList(mid)
        while tail:
            if tail.val != head.val:
                return False
            tail = tail.next
            head = head.next
        return True

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curNode = None
        nextNode = head
        while nextNode is not None:
            tmpNode = nextNode
            nextNode = nextNode.next
            tmpNode.next = curNode
            tmpNode.next = curNode
            curNode = tmpNode
        return curNode

    def midNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow


if __name__ == "__main__":
    head = ListNode(1)
    node = head
    node.next = ListNode(2)
    node = node.next
    node.next = ListNode(2)
    node = node.next
    node.next = ListNode(1)
    node = node.next

    solution = Solution()
    print(solution.isPalindrome(head))