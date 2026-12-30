# Last updated: 12/30/2026, 4:10:22 PM
1class Solution:
2    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
3        return self.deleteDuplicates(head.next) if head and head.next and head.val == head.next.val else ((head.__setattr__('next', self.deleteDuplicates(head.next)) or head) if head else head)