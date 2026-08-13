"""
206. 反转链表
给你单链表的头节点 head，请你反转链表，并返回反转后的链表。
（注：文件名 106 实际应为 206）
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
from typing import Optional

from listnode import ListNode

class Solution:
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


if __name__ == "__main__":
    head = ListNode(5)
    for i in range(4, 0, -1):
        node = ListNode(i)
        node.next = head
        head = node

    solution = Solution()
    print(solution.reverseList(head).val)