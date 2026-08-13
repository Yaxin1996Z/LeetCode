"""
2. 两数相加
给你两个非空的链表，表示两个非负的整数。它们每位数字都是按照逆序的方式存储的。
请你将两个数相加，并以相同形式返回一个表示和的链表。
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional

from listnode import ListNode

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(0)
        node = head
        jinwei = 0
        while l1 or l2 or jinwei:
            sum = jinwei
            if l1:
                sum += l1.val
                l1 = l1.next
            if l2:
                sum += l2.val
                l2 = l2.next
            node.next = ListNode(sum % 10)
            jinwei = sum // 10
            node = node.next
        return head.next


if __name__ == "__main__":
    # list1 = ListNode(2)
    # node = list1
    # node.next = ListNode(4)
    # node = node.next
    # node.next = ListNode(3)

    # list2 = ListNode(5)
    # node = list2
    # node.next = ListNode(6)
    # node = node.next
    # node.next = ListNode(4)

    # solution = Solution()
    # solution.addTwoNumbers(list1, list2)


    list1 = ListNode(9)
    node = list1
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)

    list2 = ListNode(9)
    node = list2
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)
    node = node.next
    node.next = ListNode(9)


    solution = Solution()
    head = solution.addTwoNumbers(list1, list2)  # [8,9,9,9,0,0,0,1]
    while head:
        print(head.val, end=", ")
        head = head.next
