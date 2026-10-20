# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # create 2 nodes both pointing to the same location
        dummy = node = ListNode()
        ## keep the "dummy" in the same place
        ### we will use "node" to merge the inputted lists
        ### once sorted dummy.next will give us the node's first item
        #### which corresponds to the head, the smallest item

        # continue this loop until both lists have items
        while list1 and list2:
            # check which list has the next small item to add/move/point to
            if list1.val < list2.val:
                node.next = list1 # move the node to the found item
                list1 = list1.next # pointer for the list moves one step further
            else:
                node.next = list2
                list2 = list2.next
            node = node.next # pointer for the node moves one step further
            ## this way we don't overwrite the added item. we already assigned value to node.next
            ### now node.next is undefined after this line 25.
        
        # after 1 lists items are all covered
        ## just add the remaining list
        node.next = list1  or list2
        
        return dummy.next # this is the head of the merged list, node's first added item.
        