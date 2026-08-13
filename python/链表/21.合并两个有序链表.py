"""
21. 合并两个有序链表
将两个升序链表合并为一个新的升序链表并返回。
"""

from typing import Optional

from listnode import ListNode

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        small = list1 if list1.val < list2.val else list2
        large = list2 if list1.val < list2.val else list1
        while large:
            while small.next is not None and small.next.val < large.val:
                small = small.next
            small.next, large = large, small.next
            small = small.next
        return list1 if list1.val < list2.val else list2
    
if __name__ == "__main__":
    list1 = ListNode(1)
    node = list1
    node.next = ListNode(2)
    node = node.next
    node.next = ListNode(4)

    list2 = ListNode(1)
    node = list2
    node.next = ListNode(3)
    node = node.next
    node.next = ListNode(4)
    
    solution = Solution()
    solution.mergeTwoLists(list1, list2)