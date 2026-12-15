from abc import ABC, abstractmethod

# 1. strategy
class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, numbers):
        pass

class BubbleSortStrategy(SortingStrategy):
    def sort(self, numbers):
        result = numbers.copy()
        for end in range(len(result) - 1, 0, -1):
            for i in range(end):
                if result[i] > result[i + 1]:
                    result[i], result[i + 1] = result[i + 1], result[i]
        return result

class QuickSortStrategy(SortingStrategy):
    def sort(self, numbers):
        if len(numbers) < 2:
            return numbers.copy()
        pivot = numbers[len(numbers) // 2]
        left = []
        middle = []
        right = []
        for number in numbers:
            if number < pivot:
                left.append(number)
            elif number > pivot:
                right.append(number)
            else:
                middle.append(number)
        return self.sort(left) + middle + self.sort(right)

class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy
    def set_strategy(self, strategy):
        self.strategy = strategy
    def sort_array(self, numbers):
        return self.strategy.sort(numbers)

# 2. chain of Responsibility
class Request:
    def __init__(self, kind):
        self.kind = kind

class Handler:
    def __init__(self):
        self.next_handler = None
    def set_next(self, handler):
        self.next_handler = handler
    def handle(self, request):
        if self.next_handler is not None:
            return self.next_handler.handle(request)
        return "запрос остался без обработки"

class HandlerA(Handler):
    def handle(self, request):
        if request.kind == "a":
            return "запрос обработал handlera"
        return super().handle(request)

class HandlerB(Handler):
    def handle(self, request):
        if request.kind == "b":
            return "запрос обработал handlerb"
        return super().handle(request)

# 3. iterator
class ArrayIterator:
    def __init__(self, items):
        self.items = items
        self.index = 0
    def __iter__(self):
        return self
    def has_next(self):
        return self.index < len(self.items)
    def __next__(self):
        if not self.has_next():
            raise StopIteration
        item = self.items[self.index]
        self.index += 1
        return item

def main():
    print("1. стратегия")
    numbers = [5, 2, 8, 2, 1]
    sorter = Sorter(BubbleSortStrategy())
    print("исходный список:", numbers)
    print("пузырьковая сортировка:", sorter.sort_array(numbers))
    sorter.set_strategy(QuickSortStrategy())
    print("быстрая сортировка:", sorter.sort_array(numbers))

    print("\n2. цепочка обязанностей")
    first = HandlerA()
    second = HandlerB()
    first.set_next(second)
    for kind in ("a", "b", "c"):
        request = Request(kind)
        print(kind, first.handle(request))

    print("\n3. итератор")
    iterator = ArrayIterator(["яблоко", "виноград", "киви"])
    print("первый:", next(iterator))
    for name in iterator:
        print("следующий:", name)
    print("остались элементы?", iterator.has_next())


if __name__ == "__main__":
    main()
