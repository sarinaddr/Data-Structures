class queue():
    def __init__ (self , limit=10):
        self.limit= limit
        self.list = [None]*limit
        self.front = -1
        self.rear=-1
    def insert (self,x):
        if self.rear >= self.limit -1:
            print ("queue is full")
            return -1
        if self.front==-1:
            self.front=0
            self.rear=0
            self.list[0]=x
            return x
        self.rear +=1
        self.list [self.rear]=x
    def delete (self):
        if self.front==-1 or self.front>self.rear:
            print("queue is empty")
            return -1

        k = self.list[self.front]
        if (self.rear == self.front):
            self.rear=-1
            self.front=-1
        else:
            self.front+=1
            return k 

        return k
    def is_empty(self):
        return self.front==-1 or self.front> self.rear

    def is_full(self):
        return self.rear >= self.limit -1
    
            
    
            