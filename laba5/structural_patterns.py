from abc import ABC, abstractmethod

# 1. proxy
class Database(ABC):
    @abstractmethod
    def query(self, sql):
        pass

class RealDatabase(Database):
    def query(self, sql):
        print("выполняется запрос:", sql)

class DatabaseProxy(Database):
    def __init__(self, has_access):
        self.has_access = has_access
        self.database = RealDatabase()
    def query(self, sql):
        if self.has_access:
            self.database.query(sql)
        else:
            print("доступ запрещён")

# 2. adapter
class ExternalLogger:
    def log_message(self, message):
        print("внешний логгер:", message)

class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

class LoggerAdapter(Logger):
    def __init__(self, external_logger):
        self.external_logger = external_logger
    def log(self, message):
        self.external_logger.log_message(message)

# 3. bridge
class Device(ABC):
    @abstractmethod
    def show(self, data):
        pass

class Monitor(Device):
    def show(self, data):
        print("на экране:", data)

class Printer(Device):
    def show(self, data):
        print("на бумаге:", data)

class Output(ABC):
    def __init__(self, device):
        self.device = device
    @abstractmethod
    def render(self, data):
        pass

class TextOutput(Output):
    def render(self, data):
        self.device.show("текст: " + data)

class ImageOutput(Output):
    def render(self, data):
        self.device.show("изображение: " + data)

def main():
    print("1. прокси")
    user = DatabaseProxy(False)
    admin = DatabaseProxy(True)
    sql = "SELECT * FROM students"
    user.query(sql)
    admin.query(sql)
    print("\n2. адаптер")
    external_logger = ExternalLogger()
    logger = LoggerAdapter(external_logger)
    logger.log("программа запущена")
    print("\n3. мост")
    monitor = Monitor()
    printer = Printer()
    for device in (monitor, printer):
        text = TextOutput(device)
        image = ImageOutput(device)
        text.render("привет")
        image.render("photo.png")

if __name__ == "__main__":
    main()
