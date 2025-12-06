from collections import deque

class Time:

    def timer(func):
        def wrapper(self):
            func(self)
        return wrapper

    @timer
    def work_timer(self):
        sum(range(9999999))

    def ready_timer(self):
        sum(range(99991999))

class Queue:

    def process(self):        

        recipes = ['Coffe', 'Tea', 'Sandwich', 'Pizza', 'Dessert']

        x = deque()
        t = Time()

        for i in range(len(recipes)):
            x.append(recipes[i])
            t.work_timer()  
            print('~ New order ~', recipes[i])


        print('Order list: ', x)

        for i in range(len(x)):
            y = x.popleft()
            t.ready_timer()
            print('~ Order ready ~', y)

        if len(x) == 0:
            print('~ All orders have been fulfilled ~')  

q = Queue()
q.process()