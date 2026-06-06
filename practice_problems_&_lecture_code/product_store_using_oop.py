class Productstore:
    count = 0

    def __init__(self,p_name,p_price):
        self.p_name = p_name
        self.p_price = p_price
        Productstore.count += 1  #because it is class attibute

    def get_info(self):
        print(f"price of {self.p_name} is :{self.p_price}")

    @classmethod
    def get_count(cls):
        print(f"Total product in store = {cls.count}")

    @staticmethod
    def calc_discount(price,discount):
        final_price = price - (discount * price/100)
        print(f"discount price = {final_price}")

p1 = Productstore("laptop",50000)
p2 = Productstore("phone",30000)
p3 = Productstore("TV",40000)

p1.get_info()
Productstore.get_count()
Productstore.calc_discount(p1.p_price,10)
