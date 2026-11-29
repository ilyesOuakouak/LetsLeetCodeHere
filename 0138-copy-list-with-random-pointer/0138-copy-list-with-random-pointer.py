"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None: None}          # so .next / .random = None map to None

        node = head
        while node:                        # pass 1: create all copies
            old_to_new[node] = Node(node.val)
            node = node.next

        node = head
        while node:                        # pass 2: wire next and random
            copy = old_to_new[node]
            copy.next = old_to_new[node.next]
            copy.random = old_to_new[node.random]
            node = node.next

        return old_to_new[head]