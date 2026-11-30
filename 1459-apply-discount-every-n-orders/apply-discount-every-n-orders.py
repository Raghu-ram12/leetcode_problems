class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.discount=discount
        self.products=products 
        self.prices=prices 
        self.n=n 
        self.customers=0 
        self.price_map=dict(zip(products,prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers+=1 

        n=len(product) 
        bill=0
        for i in range(n):
            bill+=amount[i]*self.price_map[product[i]] 
        
        if self.customers%self.n==0:

            bill=bill*((100-self.discount)/100) 
        
        return bill 

            


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)