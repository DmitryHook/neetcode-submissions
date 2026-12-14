# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        less_head = None
        less_tail = None

        greater_head = None
        greater_tail = None

        current = head

        while current:

            next_node = current.next
            current.next = None

            if current.val < x:

                if less_head is None:
                    less_head = current
                    less_tail = current
                else:
                    less_tail.next = current
                    less_tail = current

            else:

                if greater_head is None:
                    greater_head = current
                    greater_tail = current
                else:
                    greater_tail.next = current
                    greater_tail = current

            current = next_node

        if less_head is None:
            return greater_head

        less_tail.next = greater_head

        return less_head
