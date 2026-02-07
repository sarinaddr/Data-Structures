class dnode:
    def __init__(self, data):
        self.back = None
        self.data = data
        self.next = None


class dlink_list:
    def __init__(self):
        self.head = None

    def insert_first(self, d):
        new_node = dnode(d)
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head.back = new_node
        self.head = new_node

    def insert_last(self, d):
        new_node = dnode(d)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.back = temp

    def insert_after(self, x, d):
        if self.head is None:
            return
        temp = self.head
        while temp and temp.data != x:
            temp = temp.next

        if temp:
            new_node = dnode(d)
            new_node.next = temp.next
            new_node.back = temp
            if temp.next:
                temp.next.back = new_node
            temp.next = new_node
        else:
            print(f"Node with value {x} not found.")

    def insert_befor(self, x, d):
        if self.head is None:
            return
        if self.head.data == x:
            self.insert_first(d)
            return

        temp = self.head
        while temp and temp.data != x:
            temp = temp.next

        if temp:
            new_node = dnode(d)
            new_node.next = temp
            new_node.back = temp.back
            temp.back.next = new_node
            temp.back = new_node
        else:
            print(f"Node with value {x} not found.")

    def delete_first(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        self.head = self.head.next
        self.head.back = None

    def delete_last(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.back.next = None

    def delete_after(self, x):
        temp = self.head
        while temp and temp.data != x:
            temp = temp.next

        if temp and temp.next:
            node_to_del = temp.next
            temp.next = node_to_del.next
            if node_to_del.next:
                node_to_del.next.back = temp
        else:
            print("No node to delete after x.")

    def delete_x(self, x):
        if self.head is None:
            return
        if self.head.data == x:
            self.delete_first()
            return

        temp = self.head
        while temp and temp.data != x:
            temp = temp.next

        if temp:
            if temp.next:
                temp.back.next = temp.next
                temp.next.back = temp.back
            else:
                temp.back.next = None
        else:
            print(f"Node with value {x} not found.")