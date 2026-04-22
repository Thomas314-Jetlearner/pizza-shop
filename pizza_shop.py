class pizza_shop:
    def __init__ (self):
        self.__total_pizzas = 0

    def add_pizza(self,amount):
        if amount>0:
            self.__total_pizzas +=amount
            print(f"{amount} has been added.")
       
        else:
            print("please enter a valid amount.")
        
    def sell_pizza(self):
        if self.__total_pizzas>0:
            self.__total_pizzas-=1
            print("1 pizza sold.")

        else:
            print("our pizzas are all sold out , sorry.")

    def check_total_pizza_amount(self):
        return self.__total_pizzas
