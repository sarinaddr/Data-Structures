class queue():
    def __init__ (self , limit=10):
        self.limit= limit
        self.list = []*limit  
        self.front = -1
        self.rear=-1
    def insert (self,x):
        if self.rear >= len(self.limit-1):
            print ("queue is full")
            return -1
        if self.front==-1:
            self.front=0
            self.rear=0
            self.list[0]=x
            return
        self.rear +=1
        self.list [self.rear]=x
    def delete (self):
        if self.front==-1:
            print("queue is empty")
            
        if (self.rear == self.front):
            k = self.list [self.rear]
            self.rear=-1
            self.frame=-1
            return k 
        k = self.list[self.rear]
        self.front+=1
        return k
    
    
            
    
            