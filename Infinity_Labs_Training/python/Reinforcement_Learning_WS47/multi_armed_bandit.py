import random


class NoCoinsError(RuntimeError):
    pass


class Bandit:
    def __init__(self, p, money_unit):
        self.__p = p
        self.__gains = 0
        self.__pulled = 0
        self.__money_unit = money_unit

    def pull(self):
        if self.__money_unit.empty():
            raise NoCoinsError()
        r = int(random.uniform(0, 1) < self.__p)
        self.__pulled += 1
        self.__gains += r
        self.__money_unit.use_coin()
        return r

    @property
    def gains(self):
        return self.__gains

    @property
    def n_pulled(self):
        return self.__pulled

    @property
    def average_gain(self):
        return self.gains / self.n_pulled

    @property
    def p(self):
        if not self.__money_unit.empty():
            raise RuntimeError("cannot see the gain profile if you still have coins left")
        return self.__p


class MultiArmedBandit:
    class MoneyUnit:
        def __init__(self, coins):
            self.__coins = coins

        def use_coin(self):
            self.__coins -= 1

        def empty(self):
            return self.__coins == 0

        @property
        def coins(self):
            return self.__coins

    def __init__(self, coins=100):
        self.__money_unit = self.MoneyUnit(coins)
        self.__bandits = [Bandit(0.275 + 0.05*i, self.__money_unit) for i in range(10)]
        random.shuffle(self.__bandits)

    def __len__(self):
        return len(self.__bandits)

    def __iter__(self):
        return (b for b in self.__bandits)

    @property
    def coins(self):
        return self.__money_unit.coins

    def empty(self):
        return self.coins == 0

    @property
    def rewards(self):
        return [b.p for b in self.__bandits]

    @property
    def total_gains(self):
        return sum(b.gains for b in self.__bandits)

    def __getitem__(self, item):
        return self.__bandits[item]
