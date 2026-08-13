"""
146. LRU 缓存
    请你设计并实现一个满足 LRU (最近最少使用) 缓存约束的数据结构。

    实现 LRUCache 类：
    - LRUCache(capacity)    以正整数作为容量初始化
    - get(key)              存在则返回，否则 -1，且视为一次访问
    - put(key, value)       存在则更新，否则插入。容量满则淘汰最久未使用的

    要求：get 和 put 都是 O(1)
"""


class Node:
    """双向链表节点"""
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.len = 0
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.deleteNode(node)
            self.aheadNode(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.deleteNode(node)
            self.aheadNode(node)
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.aheadNode(node)
            self.len += 1
            if self.len > self.cap:
                self.cache.pop(self.tail.prev.key)
                self.deleteNode(self.tail.prev)
                self.len -= 1
    
    def deleteNode(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def aheadNode(self, node: Node) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node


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
