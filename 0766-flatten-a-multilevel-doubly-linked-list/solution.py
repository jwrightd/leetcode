"""
# Definition for a Node.
class Node(object):
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution(object):
    def flatten(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        # invariant is that child subtree is next of current and then the next of that is curr.next
        if head == None:
            return None
        if head.child == None:
            res = self.flatten(head.next)
            head.next = res
            if res != None:
                res.prev = head
            
        else: # has child
            nextNode = head.next
            res = self.flatten(head.child)

            head.next = res
            if res != None:
                res.prev = head
            res.prev = head

            head.child = None

            tmp = head
            while tmp.next != None:
                tmp = tmp.next
            
            res2 = self.flatten(nextNode)
            tmp.next = res2
            if res2 != None:
                res2.prev = tmp
            
            
        return head
