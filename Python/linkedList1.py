from linkedList import create_linked_list, delete_evens, print_linked_list, Node



def sumOnes(head):
    n = head
    while n != None:
        c = 0
        a = n
        if isinstance(a.data,int) == True:
            while True:
                if a == None or isinstance(a.data,int) == False:
                    break
                c += 1
                a = a.next 
            n.next = Node(c)
            n.next.next = a
            n = n.next
        n = n.next
        
    return head
    
            
            

elements = ["a",1,1,1,"b",1,"c","d",1,1,1,1,1,1,1,1,1,1]
linked_list_head = create_linked_list(elements)
head = sumOnes(linked_list_head)
print_linked_list(linked_list_head)