# Last updated: 12/25/2026, 3:39:37 PM
1class Solution:
2    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
3        if not list1: return list2
4        if not list2: return list1
5        if list1.val > list2.val: list1, list2 = list2, list1
6        list1.next = self.mergeTwoLists(list1.next, list2)
7        return list1
8
9
10# Synced seamlessly with LeetHub Pro
11# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
12# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna