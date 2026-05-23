#Three lines to make our compiler able to draw:
"""
import sys
import matplotlib.pyplot as plt
import pandas as pd


df = pd.read_csv('pandas/datajj.csv')

marca_temporal=df['Marca_temporal']
excercise=df['exercise']

replace_values = {'5 or more' : 5, '3 or less' : 3} 
times_eat=df['How_many_times_do_you_eat'].replace(['5 or more','3 or less'], [5,3])
print(marca_temporal)
print(excercise)
print(times_eat)
exercise_time=excercise
labels=times_eat
fig, ax = plt.subplots()
ax.pie(excercise, labels=marca_temporal)

"""

"""
class FoodDeliverySystem:
    order_id = 0
    orders_log = {}
    def __init__(self):
        self.menu = {
            "Burger": 150,
            "Pizza": 250,
            "Pasta": 200,
            "Salad": 120,
            "Beverages": 130,
            "Noodles": 150,
            "Sushi": 270,
            "Bakery":350
            # Add more items to the menu
        }
        self.bill_amount = 0
        
    def display_menu(self):
        if self.menu:
            nuevo_menu={}
            for i in self.menu:
                nuevo_menu[i]=f'{i} | {self.menu[i]}'
                self.menu[i]=f'{i} | {self.menu[i]}'
            print(self.menu)
            print(nuevo_menu)
        
        #Return the menu details in the following format:
        #Burger  |  150
        #Pizza   |  250
        #Pasta   |  200
        #Salad   |  120
        #Beverages  |  130
        #Noodles  |  150
        #Sushi   |  270
        #Bakery  |  350
        
        return None
        
    def place_order(self, customer_name, order_items):
        for item in order_items:
            print(order_items[item])
        order_items['status']='Placed'
        orders_log = {1: {"customer_name":customer_name, "order_items":{"item1":"Quantity"}, "status" : "Placed"}}
        
        return orders_log
        #{1: {"customer_name":customer_name, "order_items":order_items}}
        
        #Return orders log after order placed by a customer with status as "Placed", otherwise return "order placement failed"
        #orders_log = {order_id: {"customer_name":ABC, "order_items":{"item1":"Quantity"}, status = "Placed}}
        #Format:
        
        return None
        
    def pickup_order(self, order_id):
        
        #status: Picked Up	
        #Return the changed status of the order: {order_id: {"customer_name":ABC, "order_items":{"item1":"Quantity"}, status = "Picked Up"}}
        
        return None
        
    def deliver_order(self, order_id):
        
        #status: Delivered
        #Return the delivery status of order (delivered or not delivered)
        
        return None
        
    def modify_order(self, order_id, new_items):
        
        #Return the modified order with items available in menu only if the order is not picked up:
        #{order_id: {"customer_name":ABC, "order_items":{"item1":"Quantity", new_items}, status = "Placed"}}
        
        return None
    
    def generate_bill(self, order_id):
        
        #if the sum of all items > 1000
        #Amount = Sum of all items placed + 10% of total sum
        #if sum of all items < 1000
        #Amount = Sum of all items placed + 5% of total sum
        #Return the total bill amount
        
        return None
        
    def cancel_order(self, order_id):
        
        #Cancel order items for the customer if the order is not Picked Up and remove order details from orders log
        #Return the order logs. For example, if you have 3 orders, but the third order is cancelled, you need remove this from the orders log and just return the first two orders:
        #{1: {"customer_name":"clientA", "order_items":{"Burger":1,"Pasta":2},"status":"Delivered"}, 2: {"customer_name":"clientB", "order_items":{"Salad":2,"Sushi":4, "Beverages":6, "Bakery":2},"status":"Placed"}}
        
        return None
    
food=FoodDeliverySystem()
print(food.place_order("Mary Smith", {"Burger":1, "Pasta":2}), {1: {"customer_name":"Mary Smith", "order_items":{"Burger":1,"Pasta":2},"status":"Placed"}}) #{"message":"Successfully added restaurant
"""

class Divisores:

    def __init__(self, number):

        if type(number) == int and number > 0:
            self.__number = number
        else:
            raise ValueError("Initalization parameter must be a positive integer")

    def Divisores(self):
        number = self.__number
        for i in range(1, number+1):
            if number % i == 0:
                yield i



#RETO FIULL STACK
def Solve (N):
    #print(N)
    a = Divisores(N)
    #print(a.Divisores)
    suma=0
    for n in a.Divisores():
        suma+=n
        #print(n)
    
    resultado=suma-N
    #print(resultado)
    if resultado== N:
        return 'YES'
    else:
        return 'NO'
    # Write your code here
    

T = int(input())
for _ in range(T):
    N = int(input())
    out_ = Solve(N)
    print (out_)