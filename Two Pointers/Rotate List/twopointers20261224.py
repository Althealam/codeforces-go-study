# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 时间复杂度：O(n)
# - 计算链表长度：O(n)
# - 快指针先走k步：O(k)
# - 快慢指针同时移动：O(n-k)
# - 断开和重新连接链表：O(1)

# 空间复杂度：O(1)

# 将链表的每个节点向右移动k个位置 -> 将链表末尾的k个节点移动到前面
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        # 获取长度
        len_ = self.get_length(head)
        if len_==0:
            return None
        k%=len_
        if k==0:
            return head
        # 找到倒数第k个节点
        fast, slow = head, head
        # 让fast先走k步
        for _ in range(k):
            fast = fast.next
        # 让slow指向倒数第k个节点前面的节点 -> fast走n-k+1步，slow走n-k+1步，也就是让slow指向倒数第k个节点前面一个节点
        while fast.next:
            slow = slow.next
            fast = fast.next
        new_head = slow.next
        slow.next = None
        fast.next = head
        return new_head
 
    def get_length(self, head):
        len_ = 0
        cur = head
        while cur:
            len_+=1
            cur = cur.next
        return len_
        