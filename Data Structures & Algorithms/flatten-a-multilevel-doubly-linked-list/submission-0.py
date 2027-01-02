"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        def dfs(node):
            current = node
            last = None

            while current:
                next_node = current.next

                if current.child:
                    child_head = current.child

                    child_tail = dfs(child_head)

                    current.next = child_head
                    child_head.prev = current

                    current.child = None

                    if next_node:
                        child_tail.next = next_node
                        next_node.prev = child_tail

                    last = child_tail
                else:
                    last = current

                current = next_node

            return last

        if not head:
            return None

        dfs(head)

        return head
