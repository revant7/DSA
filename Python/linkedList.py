class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        

def create_linked_list(elements):
    if not elements:
        return None
    
    head = Node(elements[0])
    current = head
    
    for element in elements[1:]:
        current.next = Node(element)
        current = current.next
        
    return head

def print_linked_list(head):
    current = head
    while current:
        print(current.data, end=' ')
        current = current.next
    print()
    
def delete_evens(head):
    dummy = Node(0)
    r = dummy
    while head != None:
        if (head.data % 2) != 0:
            dummy.next = Node(head.data)
            dummy = dummy.next
        head = head.next 
    return r.next

if __name__ == "__main__":
    elements = [2, 1, 2, 3, 4, 5, 12, 14, 24, 26, 25]
    linked_list_head = create_linked_list(elements)
    head = delete_evens(linked_list_head)
    print_linked_list(head)
    
        