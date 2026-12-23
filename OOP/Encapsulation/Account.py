class Account:
        def __init__(self):
                self.owner = 'jane'
                self._address = 'ktm'
                self.__pin = '1234'
        def getPin(self):
            return self.__pin
a = Account()
print(a.owner)
a.owner = 'Ram'
print(a.owner)
print(a.getPin())

