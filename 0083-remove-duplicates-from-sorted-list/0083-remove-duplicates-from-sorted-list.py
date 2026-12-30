class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        return self.deleteDuplicates(head.next) if head and head.next and head.val == head.next.val else ((head.__setattr__('next', self.deleteDuplicates(head.next)) or head) if head else head)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna