# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        pre = head
        while pre and pre.next:
            if pre.val==pre.next.val: # 两个节点相同，则需要执行删除操作
                delete_val = pre.val 
                while pre.next and pre.next.val == delete_val: 
                    pre.next = pre.next.next # 删除操作
            else:
                pre = pre.next # 移动到下一个节点
        return head
