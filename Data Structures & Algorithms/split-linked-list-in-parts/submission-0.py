# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        length = 0
        current = head

        while current:
            length += 1
            current = current.next

        base_size = length // k
        extra_nodes = length % k

        result = []
        current = head

        for i in range(k):
            part_head = current

            part_size = base_size
            if i < extra_nodes:
                part_size += 1

            for _ in range(part_size - 1):
                current = current.next

            if current:
                next_node = current.next
                current.next = None
                current = next_node

            result.append(part_head)

        return result
