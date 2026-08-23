"""
146. LRU 缓存
    请你设计并实现一个满足 LRU (最近最少使用) 缓存约束的数据结构。

    实现 LRUCache 类：
    - LRUCache(capacity)    以正整数作为容量初始化
    - get(key)              存在则返回，否则 -1，且视为一次访问
    - put(key, value)       存在则更新，否则插入。容量满则淘汰最久未使用的

    要求：get 和 put 都是 O(1)
"""


from typing import Optional


class Node:
    """双向链表节点"""
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.start = Node()
        self.end = Node()
        self.start.next = self.end
        self.end.prev = self.start

    def get(self, key: int) -> int:
        node = self.cache.get(key)
        if node:
            self._move_to_head(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key)
        if node:
            node.value = value
            self._move_to_head(node)
            return
        node = Node(key, value)
        self.cache[key] = node
        self._add_to_head(node)
        if len(self.cache) > self.capacity:
            rmv_node = self.end.prev
            self.cache.pop(rmv_node.key)
            self._remove(rmv_node)

    def _add_to_head(self, node: Optional[Node]):
        tmp = self.start.next
        node.next, node.prev = tmp, self.start
        self.start.next, tmp.prev = node, node

    def _remove(self, node: Optional[Node]):
        node.prev.next, node.next.prev = node.next, node.prev

    def _move_to_head(self, node: Optional[Node]):
        self._remove(node)
        self._add_to_head(node)


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key, value)

if __name__ == "__main__":
    # 示例
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    r1 = lru.get(1)
    print(f"get(1) = {r1}")      # 1
    assert r1 == 1

    lru.put(3, 3)                # 淘汰 key=2
    r2 = lru.get(2)
    print(f"get(2) = {r2}")      # -1
    assert r2 == -1

    lru.put(4, 4)                # 淘汰 key=1
    r3 = lru.get(1)
    print(f"get(1) = {r3}")      # -1
    assert r3 == -1

    r4 = lru.get(3)
    print(f"get(3) = {r4}")      # 3
    assert r4 == 3

    r5 = lru.get(4)
    print(f"get(4) = {r5}")      # 4
    assert r5 == 4

    print("✅ 所有测试通过！")
