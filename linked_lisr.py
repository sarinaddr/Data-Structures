class Node():
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList():
    def __init__(self):
        self.head = None

    def insert_first(self, x):
        if self.head is None:
            self.head = Node(x)
        else:
            a=Node(x)
            a.next = self.head
            self.head = a

    def insert_last(self, x):
        if self.head is None:
            self.head = Node(x)
        else:
            a=Node(x)
            c=self.head
            while c.next!=None:
                c = c.next
            c.next = a
#گره شامل y رو به بعد از گره شامل x اضاقه میکنیم
    def insert_after(self, x, y):
        if self.head is None:
            print("LinkedList is empty")
        else:
            c=self.head
            while c!=None:
                if c.data==x:
                    a=Node(y)
                    a.next=c.next
                    c.next=a
                    return
                c = c.next
        print("x is not in linked list")

    def insert_before(self, x, y):
        if self.head is None:
            print("LinkedList is empty")
            return
        if self.head.data==x:
            a=Node(y)
            a.next=self.head
            self.head=a
            return
        c=self.head
        while c.next!=None:
            if c.next.data==x:
                a=Node(y)
                a.next=c.next
                c.next=a
                return
            c = c.next
        print("x is not in linked list")

    def delete_first(self):
        if self.head is None:
            print("LinkedList is empty")
            return
        c=self.head
        self.head=c.next
        del c
    def delete_last(self):
        if self.head is None:
            print("LinkedList is empty")
            return
        if self.head.next==None:
            self.delete_first()
            return
        else:
            c=self.head
            while c.next.next!=None:
                c = c.next
            del c.next
            c.next=None

    def del_after(self, x):
        if self.head is None:
            print("LinkedList is empty")
            return
        if self.head.next==None:
            print("error")
            return
        c=self.head
        while c.next!=None:
            if c.data==x:
                if c.next!=None:
                    a=c.next
                    c.next=c.next.next
                    del a
                    return
            c=c.next
        print("x is not in linked list")

    def del_befor (self, x):
        if self.head is None or self.head.next is None:
            print("LinkedList too short")
            return
        if self.head.next.data==x:
            self.delete_first()
            return

        c=self.head
        while c.next and c.next.next!=None:
            if c.next.next.data==x:
                c.next=c.next.next
                return
            c = c.next
        print("x is not in linked list")

    def del_x(self, x):
        if self.head is None:
            print("LinkedList is empty")
            return
        if self.head.data==x:
            self.del_first()
            return

        c=self.head
        while c.next!=None:
            if c.next.data==x:
                c.next=c.next.next
                return
            c = c.next
        print("x is not in linked list")



    def del_all(self):
        while self.head != None:
            a = self.head
            self.head = a.next
            del a


