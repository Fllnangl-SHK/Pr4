from enum import Enum
from math import pi, sqrt


#human cup
class Cup:
#круж с опр об жид
    def __init__(self, capacity: float, current_volume: float = 0.0):
        self.capacity = capacity          # максимальный объём
        self.current_volume = min(current_volume, capacity)

    def drink(self, amount: float) -> float:
        #выпить из кружки (возвращает рельно выпитый объём прикинь)
        if amount <= 0:
            return 0.0
        drunk = min(amount, self.current_volume)
        self.current_volume -= drunk
        return drunk

    def fill(self, amount: float):
        #долить не больше объёма
        self.current_volume = min(self.current_volume + amount, self.capacity)

    def __str__(self):
        return f"Кружка({self.current_volume:.1f}/{self.capacity:.1f} л)"


class Person:
    # антинелегал (кто может пить)
    def __init__(self, name: str):
        self.name = name

    def drink_from_cup(self, cup: Cup, amount: float):
        drunk = cup.drink(amount)
        print(f"{self.name} выпил {drunk:.1f} л. Осталось в кружке: {cup.current_volume:.1f} л")
        return drunk


#Я (ну типо шкаф)
class Cabinet:
    #шкаф с именами
    def __init__(self):
        self.sections = {}   # отделение -> предмет (или None, если пусто)

    def add_section(self, name: str):
        if name not in self.sections:
            self.sections[name] = None
        else:
            print(f"Отделение '{name}' уже существует")

    def put_item(self, section_name: str, item: str):
        if section_name in self.sections:
            self.sections[section_name] = item
            print(f"Предмет '{item}' помещён в отделение '{section_name}'")
        else:
            print(f"Отделение '{section_name}' не найдено")

    def take_item(self, section_name: str) -> str:
        if section_name in self.sections:
            item = self.sections[section_name]
            if item is not None:
                self.sections[section_name] = None
                print(f"Предмет '{item}' взят из отделения '{section_name}'")
                return item
            else:
                print(f"Отделение '{section_name}' пусто")
                return None
        else:
            print(f"Отделение '{section_name}' не найдено")
            return None


#Жёсткий жим лёжа
class Plate:
    #блинчик
    def __init__(self, weight: float):
        self.weight = weight

    def __repr__(self):
        return f"Блин({self.weight} кг)"


class Barbell:
    #гриф можно слева можно справа
    def __init__(self, max_load: float):
        self.max_load = max_load          # макс (СКАЧАЙ МАКС)
        self.left_plates = []             # слева
        self.right_plates = []            # справа

    @property
    def total_weight(self) -> float:
        return sum(p.weight for p in self.left_plates) + sum(p.weight for p in self.right_plates)

    def add_plate_left(self, plate: Plate):
        if self.total_weight + plate.weight <= self.max_load:
            self.left_plates.append(plate)
            print(f"Блин {plate.weight} кг добавлен слева. Текущий вес: {self.total_weight} кг")
        else:
            print(f"Невозможно добавить блин {plate.weight} кг: превышение максимальной нагрузки ({self.max_load} кг)")

    def add_plate_right(self, plate: Plate):
        if self.total_weight + plate.weight <= self.max_load:
            self.right_plates.append(plate)
            print(f"Блин {plate.weight} кг добавлен справа. Текущий вес: {self.total_weight} кг")
        else:
            print(f"Невозможно добавить блин {plate.weight} кг: превышение максимальной нагрузки ({self.max_load} кг)")

    def remove_plate_left(self):
        if self.left_plates:
            removed = self.left_plates.pop()
            print(f"Блин {removed.weight} кг снят слева. Текущий вес: {self.total_weight} кг")
            return removed
        else:
            print("Слева нет блинов")
            return None

    def remove_plate_right(self):
        if self.right_plates:
            removed = self.right_plates.pop()
            print(f"Блин {removed.weight} кг снят справа. Текущий вес: {self.total_weight} кг")
            return removed
        else:
            print("Справа нет блинов")
            return None


#валюта
class CurrencyConverter:
    #с фикспрайсом
    def __init__(self, rates: dict = None):
        # Курсы относительно базовой валюты (например, USD)
        self.rates = rates if rates else {
            "USD": 1.0,
            "EUR": 0.92,
            "RUB": 92.5,
            "CNY": 7.25
        }

    def convert(self, amount: float, from_currency: str, to_currency: str) -> float:
        if from_currency not in self.rates or to_currency not in self.rates:
            raise ValueError("Неизвестная валюта")
        # Переводим в базовую (USD), затем в целевую
        base_amount = amount / self.rates[from_currency]
        return base_amount * self.rates[to_currency]


#колымага с её состояними
class CarState(Enum):
    STOPPED = 1
    MOVING = 2
    TURNING = 3


class Car:
    #авто меняющий состояния
    def __init__(self, model: str):
        self.model = model
        self.state = CarState.STOPPED

    def start(self):
        if self.state == CarState.STOPPED:
            self.state = CarState.MOVING
            print(f"{self.model}: начал движение")
        else:
            print(f"{self.model}: невозможно начать движение из состояния {self.state.name}")

    def stop(self):
        if self.state in (CarState.MOVING, CarState.TURNING):
            self.state = CarState.STOPPED
            print(f"{self.model}: остановился")
        else:
            print(f"{self.model}: уже остановлен")

    def turn(self, direction: str):
        if self.state == CarState.MOVING:
            self.state = CarState.TURNING
            print(f"{self.model}: поворачивает {direction}")
            # После поворота снова переходим в движение (или можно оставить логику)
            self.state = CarState.MOVING
        else:
            print(f"{self.model}: нельзя повернуть в состоянии {self.state.name}")


#геом фиг
class Shape:
    #баз класс геом фиг
    def area(self) -> float:
        raise NotImplementedError("Метод area должен быть переопределён в подклассе")

    def __str__(self):
        return f"{self.__class__.__name__}(площадь={self.area():.2f})"


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Формула Герона
        s = (self.a + self.b + self.c) / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius ** 2


#конвертер систем счисленеия
class NumberSystemConverter:
    #перевод между десятиричной, 16 и 8 системами
    @staticmethod
    def to_decimal(number_str: str, base: int) -> int:
        #перевод стр числа с осн base в десяточку
        if base == 10:
            return int(number_str)
        elif base == 16:
            return int(number_str, 16)
        elif base == 8:
            return int(number_str, 8)
        else:
            raise ValueError("Поддерживаются только основания 8, 10, 16")

    @staticmethod
    def from_decimal(number: int, base: int) -> str:
        #детсяка с басе 8 10 16
        if base == 10:
            return str(number)
        elif base == 16:
            return hex(number)[2:].upper()  # без '0x'
        elif base == 8:
            return oct(number)[2:]          # без '0o'
        else:
            raise ValueError("Поддерживаются только основания 8, 10, 16")

    @staticmethod
    def convert(number_str: str, from_base: int, to_base: int) -> str:
        #прямой перевод чисоа из одной сисемы в другую
        decimal = NumberSystemConverter.to_decimal(number_str, from_base)
        return NumberSystemConverter.from_decimal(decimal, to_base)


# список фигур с поиском макс площади
class ShapeCollection:
    #колекция гео фиг с доп опер
    def __init__(self):
        self.shapes = []

    def add(self, shape: Shape):
        self.shapes.append(shape)

    def max_area_shape(self) -> Shape:
        #возвр фиг с макс площ
        if not self.shapes:
            raise ValueError("Коллекция пуста")
        return max(self.shapes, key=lambda s: s.area())

    def list_shapes(self):
        for shape in self.shapes:
            print(shape)


#ПОЖАЛУЙСТА РАБОТАЙ ХОТЯ БЫ С 11 РАЗА
if __name__ == "__main__":
    print("1. Кружка и Человек")
    cup = Cup(capacity=0.5, current_volume=0.5)
    person = Person("АРтём")
    person.drink_from_cup(cup, 0.2)
    person.drink_from_cup(cup, 0.4)  # попытка выпить больше, чем осталось

    print("2. Шкаф")
    cabinet = Cabinet()
    cabinet.add_section("верхняя полка")
    cabinet.add_section("ящик")
    cabinet.put_item("верхняя полка", "шапка")
    cabinet.put_item("ящик", "носки")
    cabinet.take_item("верхняя полка")
    cabinet.take_item("ящик")
    cabinet.take_item("ящик")  # пусто

    print("3. Гриф и Блины")
    barbell = Barbell(max_load=200)
    plate10 = Plate(10)
    plate25 = Plate(25)
    barbell.add_plate_left(plate25)
    barbell.add_plate_left(plate25)
    barbell.add_plate_right(plate10)
    barbell.remove_plate_left()
    barbell.add_plate_right(Plate(150))  # превышение

    print("4. Конвертер валют")
    converter = CurrencyConverter()
    print(f"100 USD -> EUR: {converter.convert(100, 'USD', 'EUR'):.2f}")
    print(f"500 RUB -> CNY: {converter.convert(500, 'RUB', 'CNY'):.2f}")

    print("5. Автомобиль с состояниями")
    car = Car("Toyota Camry")
    car.start()
    car.turn("налево")
    car.stop()
    car.stop()  # уже остановлен

    print("6. Геометрические фигуры")
    rect = Rectangle(4, 5)
    tri = Triangle(3, 4, 5)
    circ = Circle(2)
    print(rect, tri, circ, sep="\n")

    print("7. Конвертер систем счисления")
    ns = NumberSystemConverter()
    print(f"1A (16) -> 10: {ns.convert('1A', 16, 10)}")
    print(f"255 (10) -> 16: {ns.convert('255', 10, 16)}")
    print(f"77 (8) -> 16: {ns.convert('77', 8, 16)}")

    print("8. Список фигур с максимальной площадью")
    collection = ShapeCollection()
    collection.add(rect)
    collection.add(tri)
    collection.add(circ)
    collection.list_shapes()
    max_shape = collection.max_area_shape()
    print(f"Фигура с максимальной площадью: {max_shape}")