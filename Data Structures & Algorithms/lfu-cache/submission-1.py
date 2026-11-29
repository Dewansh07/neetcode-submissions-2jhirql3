class Node:
    def __init__(self,key,val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        self.freq = 1

class DLL:
    def __init__(self):
        self.oldest = Node(0,0)
        self.latest = Node(0,0)
        self.oldest.next = self.latest
        self.latest.prev = self.oldest
        self.size = 0
    def remove(self,node):
        prev,next = node.prev, node.next
        prev.next = next
        next.prev = prev
        self.size-=1
    def insert(self,node):
        prev = self.latest.prev
        next = self.latest
        prev.next = next.prev = node
        node.next = next
        node.prev = prev
        self.size+=1

class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity
        self.bucket = defaultdict(DLL)
        self.min_freq = 0

    def bump(self, node):
        old = node.freq
        self.bucket[old].remove(node)
        node.freq+=1
        self.bucket[node.freq].insert(node)
        if old == self.min_freq and self.bucket[old].size == 0:
            self.min_freq+=1

    def get(self, key: int) -> int:
        if key in self.cache:
            self.bump(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return
        if key in self.cache:
            self.cache[key].val = value
            self.bump(self.cache[key])
            return 
        if len(self.cache) == self.cap:
            lfu = self.bucket[self.min_freq].oldest.next
            self.bucket[self.min_freq].remove(lfu)
            del self.cache[lfu.key]
        self.cache[key] = Node(key,value)
        self.bucket[1].insert(self.cache[key])
        self.min_freq = 1
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)