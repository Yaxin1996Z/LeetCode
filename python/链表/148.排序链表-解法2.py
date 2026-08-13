"""
148. 排序链表

给你链表的头结点 head，请将其按 升序 排列并返回 排序后的链表。

进阶：你可以在 O(n log n) 时间复杂度和常数级空间复杂度下，对链表进行排序吗？

示例 1：
输入：head = [4,2,1,3]
输出：[1,2,3,4]

示例 2：
输入：head = [-1,5,3,4,0]
输出：[-1,0,3,4,5]

示例 3：
输入：head = []
输出：[]

提示：
- 链表中节点的数目在范围 [0, 5 * 10^4] 内
- -10^5 <= Node.val <= 10^5

进阶思路提示：
- O(n log n) 时间 + 常数级空间 -> 自底向上归并排序（bottom-up merge sort）
- 拆分阶段用快慢指针找中点 -> 自顶向下（递归栈 O(log n) 空间）
- 合并阶段复用 21.合并两个有序链表 的 mergeTwoLists
"""

from listnode import ListNode
from typing import Optional


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 解法：自底向上，两两合并，
        if not head or not head.next:
            return head

        node = head.next
        length = 1
        while node:
            node = node.next
            length += 1

        dummy = ListNode(0, head)
        sub_len = 1
        while sub_len < length:
            prev = dummy  # 记录每次合并后的前序节点
            cur = dummy.next
            while cur:
                # 分割 第一个 子链
                tail = prev  # 记录子链的尾节点
                head1 = cur
                for _ in range(sub_len):
                    if not cur:
                        break
                    tail = cur
                    cur = cur.next
                tail.next = None   # 断开子链1

                # 分割 下一个 子链
                head2 = cur
                for _ in range(sub_len):
                    if not cur:
                        break
                    tail = cur
                    cur = cur.next
                tail.next = None   # 断开子链2

                prev.next, prev = self.mergeList(head1, head2)  # 合并子链1和子链2

            sub_len *= 2
        return dummy.next
    
    def mergeList(self, head1: Optional[ListNode], head2: Optional[ListNode]):
        dummy = ListNode(0)
        cur = dummy
        while head1 and head2:
            if head1.val < head2.val:
                cur.next = head1
                head1 = head1.next
            else:
                cur.next = head2
                head2 = head2.next
            cur = cur.next
        cur.next = head1 if head1 else head2
        while cur.next:
            cur = cur.next
        return dummy.next, cur


def build_list(values: list) -> Optional[ListNode]:
    """辅助函数：从列表构建链表"""
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_array(head: Optional[ListNode]) -> list:
    """辅助函数：将链表转为列表，方便验证"""
    res = []
    cur = head
    while cur:
        res.append(cur.val)
        cur = cur.next
    return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：常规 4 节点
    head1 = build_list([4, 2, 1, 3])
    result1 = sol.sortList(head1)
    arr1 = list_to_array(result1)
    expected1 = [1, 2, 3, 4]
    print(f"测试1: {arr1}（期望: {expected1}）")
    assert arr1 == expected1, f"期望 {expected1}，得到 {arr1}"

    # 测试用例 2：含负数
    head2 = build_list([-1, 5, 3, 4, 0])
    result2 = sol.sortList(head2)
    arr2 = list_to_array(result2)
    expected2 = [-1, 0, 3, 4, 5]
    print(f"测试2: {arr2}（期望: {expected2}）")
    assert arr2 == expected2, f"期望 {expected2}，得到 {arr2}"

    # 测试用例 3：空链表
    head3 = build_list([])
    result3 = sol.sortList(head3)
    arr3 = list_to_array(result3)
    print(f"测试3（空链表）: {arr3}（期望: []）")
    assert arr3 == [], f"期望 []，得到 {arr3}"

    # 测试用例 4：单节点
    head4 = build_list([1])
    result4 = sol.sortList(head4)
    arr4 = list_to_array(result4)
    expected4 = [1]
    print(f"测试4（单节点）: {arr4}（期望: {expected4}）")
    assert arr4 == expected4, f"期望 {expected4}，得到 {arr4}"

    # 测试用例 5：已升序
    head5 = build_list([1, 2, 3, 4, 5])
    result5 = sol.sortList(head5)
    arr5 = list_to_array(result5)
    expected5 = [1, 2, 3, 4, 5]
    print(f"测试5（已升序）: {arr5}（期望: {expected5}）")
    assert arr5 == expected5, f"期望 {expected5}，得到 {arr5}"

    # 测试用例 6：降序
    head6 = build_list([5, 4, 3, 2, 1])
    result6 = sol.sortList(head6)
    arr6 = list_to_array(result6)
    expected6 = [1, 2, 3, 4, 5]
    print(f"测试6（降序）: {arr6}（期望: {expected6}）")
    assert arr6 == expected6, f"期望 {expected6}，得到 {arr6}"

    # 测试用例 7：含重复元素
    head7 = build_list([3, 1, 2, 3, 1, 2])
    result7 = sol.sortList(head7)
    arr7 = list_to_array(result7)
    expected7 = [1, 1, 2, 2, 3, 3]
    print(f"测试7（含重复）: {arr7}（期望: {expected7}）")
    assert arr7 == expected7, f"期望 {expected7}，得到 {arr7}"

    # 测试用例 8：两节点逆序
    head8 = build_list([2, 1])
    result8 = sol.sortList(head8)
    arr8 = list_to_array(result8)
    expected8 = [1, 2]
    print(f"测试8（两节点逆序）: {arr8}（期望: {expected8}）")
    assert arr8 == expected8, f"期望 {expected8}，得到 {arr8}"

    # 测试用例 9：奇数长度
    head9 = build_list([4, 19, 14, 5, -3, 1, 8])
    result9 = sol.sortList(head9)
    arr9 = list_to_array(result9)
    expected9 = [-3, 1, 4, 5, 8, 14, 19]
    print(f"测试9（奇数长度）: {arr9}（期望: {expected9}）")
    assert arr9 == expected9, f"期望 {expected9}，得到 {arr9}"

    # 测试用例 10：偶数长度，全部相同
    head10 = build_list([2, 2, 2, 2])
    result10 = sol.sortList(head10)
    arr10 = list_to_array(result10)
    expected10 = [2, 2, 2, 2]
    print(f"测试10（全相同）: {arr10}（期望: {expected10}）")
    assert arr10 == expected10, f"期望 {expected10}，得到 {arr10}"

    print("\n所有测试通过！")
