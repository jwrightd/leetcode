class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.cnt = 0
        self.discount = discount
        self.prod = {}
        L = len(products)
        for i in range(L):
            self.prod[products[i]] = prices[i]
        

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.cnt += 1
        bill = 0
        N = len(product)
        for i in range(N):
            bill += self.prod[product[i]] * amount[i]

        return bill * (float(100 - self.discount) / 100) if self.cnt % self.n == 0 else bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
