class OutOfStockError(Exception):
    def __init__(self, product):
        super().__init__(f"'{product}' is ot of stock ")

    def purchase (product, stock):
        if stock == 0:
            raise OutOfStockError