class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.discount=discount
        self.n=n
        self.values = {}
        for pro,pri in zip(products,prices):
            self.values[pro]=pri
        self.customer = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer+=1
        total = 0
        for p,a in zip(product,amount):
            total += (a*self.values[p])
        res=total
        if self.customer%self.n==0:
            res = total*((100-self.discount)/100)
        return res

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)