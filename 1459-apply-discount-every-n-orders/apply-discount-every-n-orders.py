class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.pp = {products[i]: prices[i] for i in range(len(products))}
        self.d = discount / 100
        self.x = 0

    def total(self, prds, amts, d):
        ans = 0

        for i in range(len(prds)):
            ans += self.pp[prds[i]] * (1-d) * amts[i]
        return ans

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.x += 1
        return self.total(product, amount, 0 if self.x % self.n else self.d)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)