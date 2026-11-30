class Cashier:
    def __init__(self,n:int,discount:int,products:list[int],prices:list[int]):
        self.n=n 
        self.discount=discount 
        self.price_map={products[i]:prices[i] for i in range(len(products))}
        self.customer_count=0 
    def getBill(self,product:list[int],amount:list[int]) -> float:
        self.customer_count+=1 
        subtotal=0 
        for i in range(len(product)):
            subtotal+=amount[i]*self.price_map[product[i]]
        if self.customer_count%self.n==0:
            subtotal=subtotal*(100-self.discount)/100 
        return float(subtotal)