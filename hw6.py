from abc import ABC, abstractmethod
#1
class Pizza(ABC):
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def get_cost(self):
        pass

class BasePizza(Pizza):
    def get_description(self):
        return "Тісто"

    def get_cost(self):
        return 50

class PizzaDecorator(Pizza):
    def __init__(self, pizza: Pizza):
        self._pizza = pizza

    def get_description(self):
        return self._pizza.get_description()

    def get_cost(self):
        return self._pizza.get_cost()

class Cheese(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", Сир"

    def get_cost(self):
        return self._pizza.get_cost() + 20


class Tomato(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", Помідори"

    def get_cost(self):
        return self._pizza.get_cost() + 10


class Ham(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", Шинка"

    def get_cost(self):
        return self._pizza.get_cost() + 25


class Pineapple(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", Ананас"

    def get_cost(self):
        return self._pizza.get_cost() + 15


class Mushrooms(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", Гриби"

    def get_cost(self):
        return self._pizza.get_cost() + 15


def margherita():
    pizza = BasePizza()
    pizza = Tomato(pizza)
    pizza = Cheese(pizza)
    return pizza


def four_cheese():
    pizza = BasePizza()
    pizza = Cheese(Cheese(Cheese(Cheese(pizza))))
    return pizza


def capricciosa():
    pizza = BasePizza()
    pizza = Cheese(pizza)
    pizza = Ham(pizza)
    pizza = Mushrooms(pizza)
    return pizza


def hawaiian():
    pizza = BasePizza()
    pizza = Cheese(pizza)
    pizza = Ham(pizza)
    pizza = Pineapple(pizza)
    return pizza


p = hawaiian()
print(p.get_description())
print(p.get_cost())
#1
class Ship:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def info(self):
        return f"{self.name}, швидкість: {self.speed} вузлів"
    
class Frigate(Ship):
    def __init__(self, name, speed, missiles):
        super().__init__(name, speed)
        self.missiles = missiles

    def info(self):
        return f"Фрегат {self.name}, швидкість: {self.speed}, ракети: {self.missiles}"


class Destroyer(Ship):
    def __init__(self, name, speed, torpedoes):
        super().__init__(name, speed)
        self.torpedoes = torpedoes

    def info(self):
        return f"Есмінець {self.name}, швидкість: {self.speed}, торпеди: {self.torpedoes}"


class Cruiser(Ship):
    def __init__(self, name, speed, helicopters):
        super().__init__(name, speed)
        self.helicopters = helicopters

    def info(self):
        return f"Крейсер {self.name}, швидкість: {self.speed}, гелікоптери: {self.helicopters}"
class Port:
    def __init__(self):
        self.ships = []

    def add_ship(self, ship: Ship):
        self.ships.append(ship)

    def __iter__(self):
        return iter(self.ships)
port = Port()

port.add_ship(Frigate("F-1", 50, 15))
port.add_ship(Destroyer("D-1", 60, 10))
port.add_ship(Cruiser("C-1", 30, 2))
for ship in port:
    print(ship.info())