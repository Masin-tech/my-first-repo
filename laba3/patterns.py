from abc import ABC, abstractmethod

# 1. singleton
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.language = "ru"
        return cls._instance

# 2. factory method
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

class ConsoleLogger(Logger):
    def log(self, message):
        print("консоль:", message)

class FileLogger(Logger):
    def log(self, message):
        with open("app.log", "a", encoding="utf-8") as file:
            print(message, file=file)

class LoggerFactory(ABC):
    @abstractmethod
    def create_logger(self):
        pass
    def log_message(self, message):
        logger = self.create_logger()
        logger.log(message)

class ConsoleLoggerFactory(LoggerFactory):
    def create_logger(self):
        return ConsoleLogger()

class FileLoggerFactory(LoggerFactory):
    def create_logger(self):
        return FileLogger()

# 3. abstract factory
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class WindowsButton(Button):
    def render(self):
        return "кнопка windows"

class MacButton(Button):
    def render(self):
        return "кнопка macos"

class Checkbox(ABC):
    @abstractmethod
    def render(self):
        pass

class WindowsCheckbox(Checkbox):
    def render(self):
        return "флажок windows"

class MacCheckbox(Checkbox):
    def render(self):
        return "флажок macos"


class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass
    @abstractmethod
    def create_checkbox(self):
        pass

class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()
    def create_checkbox(self):
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()
    def create_checkbox(self):
        return MacCheckbox()


def show_interface(factory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    print(button.render(), checkbox.render(), sep=", ")

# 4. builder
class Pizza:
    def __init__(self):
        self.dough = None
        self.sauce = None
        self.topping = None


class PizzaBuilder(ABC):
    def __init__(self):
        self.reset()
    def reset(self):
        self._pizza = Pizza()
    def get_result(self):
        return self._pizza
    @abstractmethod
    def make_dough(self):
        pass
    @abstractmethod
    def add_sauce(self):
        pass
    @abstractmethod
    def add_topping(self):
        pass

class HawaiianPizzaBuilder(PizzaBuilder):
    def make_dough(self):
        self._pizza.dough = "тонкое тесто"
    def add_sauce(self):
        self._pizza.sauce = "томатный соус"
    def add_topping(self):
        self._pizza.topping = "ветчина и ананас"

class PizzaDirector:
    def make_pizza(self, builder):
        builder.reset()
        builder.make_dough()
        builder.add_sauce()
        builder.add_topping()
        return builder.get_result()

def main():
    print("1. singleton")
    first = Settings()
    first.language = "en"
    second = Settings()
    print("один объект?", first is second)
    print("язык:", second.language)

    print("\n2. factory method")
    ConsoleLoggerFactory().log_message("программа запущена")
    FileLoggerFactory().log_message("программа запущена")
    print("сообщение записано в app.log")

    print("\n3. abstract factory")
    show_interface(WindowsFactory())
    show_interface(MacFactory())

    print("\n4. builder")
    director = PizzaDirector()
    pizza = director.make_pizza(HawaiianPizzaBuilder())
    print("гавайская пицца:", pizza.dough, pizza.sauce, pizza.topping)


if __name__ == "__main__":
    main()
