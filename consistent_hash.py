import hashlib
import bisect

class ConsistentHashRing:
    def __init__(self, nodes=None, virtual_nodes=100):
        self.virtual_nodes = virtual_nodes
        self.ring = {}          # hash_value -> real_node_name
        self.sorted_keys = []   # sorted list of hash values, for fast lookup

        if nodes:
            for node in nodes:
                self.add_node(node)

    def _hash(self, key):
        # turns any string into a big number using md5
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node):
        for i in range(self.virtual_nodes):
            virtual_key = f"{node}#{i}"
            hash_value = self._hash(virtual_key)
            self.ring[hash_value] = node
            bisect.insort(self.sorted_keys, hash_value)

    def remove_node(self, node):
        for i in range(self.virtual_nodes):
            virtual_key = f"{node}#{i}"
            hash_value = self._hash(virtual_key)
            if hash_value in self.ring:
                del self.ring[hash_value]
                self.sorted_keys.remove(hash_value)

    def get_node(self, key):
        if not self.ring:
            return None
        hash_value = self._hash(key)
        # find the first node clockwise from this hash value
        index = bisect.bisect(self.sorted_keys, hash_value)
        if index == len(self.sorted_keys):
            index = 0  # wrap around the ring
        return self.ring[self.sorted_keys[index]]
