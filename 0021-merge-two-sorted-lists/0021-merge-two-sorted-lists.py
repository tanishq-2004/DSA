class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list1: return list2
        if not list2: return list1
        if list1.val > list2.val: list1, list2 = list2, list1
        list1.next = self.mergeTwoLists(list1.next, list2)
        return list1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna