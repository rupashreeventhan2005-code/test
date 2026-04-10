class shop:
    def __init__(self):
        self.total=0
    def add(self,price):
        self.total+=price
    def remove(self,price):
        self.total-=price
    def show(self):
        print(self.total)
c=shop()
c.add(3000)
c.add(2000)
c.add(1000)
c.remove(1000)
c.show()

    