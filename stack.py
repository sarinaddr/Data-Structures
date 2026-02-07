class stack():
    def __init__ (self , limit=10):
        self.limit=limit
        self.stack = []
        
    def push (self , x):
        if len(self.stack) >= self.limit:
            print("stack is full")
        else:
            self.stack.append(x)
    def pop (self):
        if len (self.stack)==0:
            print ("stack is empty")
        else :
            return self.stack .pop()
            
    def peek(self):
        if len(self.stack)<=0 :
            print("stack is empty")
            return -1
        else :
            return self.stack[-1]
        
    def find (self , x):
        if len(self.stack)<=0:
            print("stack is empty")
            return -1
        else:
            for i in range(len(self.stack)):
                if self.stack[i]==x:
                    return i
            return -1


    def replace (self , x , y ):
        if len(self.stack)<=0:
            print("stack is empty")
            return -1
        else:
            for i in range(len(self.stack)):
                if self.stack[i]==x:
                    self.stack[i]=y
                    return True
            return False

    def show(self):
        return self.stack

    def display (self):
        if len(self.stack)<=0:
            print("stack is empty")
            return -1
        else:
            for i in reversed(self.stack):
                print(i)
    