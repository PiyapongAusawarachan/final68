class Person:
    def __init__(self, name, item):
        self.name = name
        self.item = item
        
        
    def introduce(self):
        print(f"Hi, I'm {self.name}.")
    
class Customer(Person):
    def __init__(self, name, item, address):
        super().__init__(name, item)
        self.address = address
        
        
    def place_order(self, item):
        pass
    
    
class Driver(Person):
    def __init__(self, name, item, dname , vehicle):
        super().__init__(name, item)
        self.dname = dname
        self.vehicle = vehicle
        
    def deliver(self):
        print(f"{self.dname} is delivering {self.item} to {self.name} using {self.vehicle}.")
        
class DeliveryOrder:
    def __init__(self, dname, customer, item ):
        self.dname = dname
        self.customer = customer
        self.item = item
        self.status = "preparing"
        
    def assign_driver(driver):
        pass
    
    def summary(self):
        print("Order Summary:")
        print(f"Item: {self.item}")
        print(f"Customer: {self.customer}")
        print(f"Status: {self.status}")
        print(f"Driver: {self.dname}")
         
         
n = input("Enter your customer1: ")
n2 = input("Enter your customer2: ")
driver = input("Choose your driver: ")
o1 = input("Place your Order: ")
o2 = input("Place your Order: ")
x = Person(n, o1)
x2 = Person(n2, o2)
x3 = Person(driver, o1)


add = input("Where do you want to deliver: ")
add2 = input("For second order where do you want to deliver: ")

veh = input("What vehicle do you want: ")
su = DeliveryOrder(driver, n, o1)

su2 = DeliveryOrder(driver, n2, o2)


c = Customer(n, o1, add)
c2 = Customer(n2, o2, add2)
dr = Driver(n, o1, driver, veh)
dr2 = Driver(n2, o2, driver, veh)
x.introduce()
x2.introduce()
x3.introduce()
print()
su.summary()
print()
su2.summary()
print()
dr.deliver()
dr2.deliver()
print()
print("Final Status:")
print(f"Order for {o1} → delivered")
print(f"Order for {o2} → delivered")








        
    
        
        
    