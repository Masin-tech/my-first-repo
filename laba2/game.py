from abc import ABC, abstractmethod

class GameObject:
    def __init__(self, object_id: int, name: str, x: int, y: int):
        self._id = object_id
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y

class Unit(GameObject):
    def __init__(self, object_id, name, x, y, hp: float):
        super().__init__(object_id, name, x, y)
        if hp < 0:
            raise ValueError("Здоровье не может быть отрицательным!")
        self._hp = float(hp)

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным!")
        self._hp = max(0.0, self._hp - damage)

class Building(GameObject):
    def __init__(self, object_id, name, x, y, built: bool):
        super().__init__(object_id, name, x, y)
        self._built = built

    def isBuilt(self) -> bool:
        return self._built

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: Unit) -> None:
        pass

class Moveable(ABC):
    @abstractmethod
    def moveTo(self, x: int, y: int) -> None:
        pass

class Archer(Unit, Attacker, Moveable):
    def attack(self, unit: Unit) -> None:
        if self.isAlive():
            unit.receiveDamage(10.0)

    def moveTo(self, x: int, y: int) -> None:
        if self.isAlive():
            self._x = x
            self._y = y

class Fort(Building, Attacker):
    def attack(self, unit: Unit) -> None:
        if self.isBuilt():
            unit.receiveDamage(25.0)

class MobileHouse(Building, Moveable):
    def moveTo(self, x: int, y: int) -> None:
        if self.isBuilt():
            self._x = x
            self._y = y

def main():
    archer = Archer(1, "лучник", 0, 0, 50)
    fort = Fort(2, "крепость", 4, 2, True)
    house = MobileHouse(3, "дом", 1, 1, True)
    target = Unit(4, "страж", 5, 2, 30)

    for obj in (archer, house):
        obj.moveTo(obj.getX() + 1, obj.getY())
        print(f"{obj.getName()} переместился в ({obj.getX()}, {obj.getY()})")

    print(f"{target.getName()} до атак имеет {target.getHp()} HP")
    for attacker in (archer, fort):
        attacker.attack(target)
        print(f"Атакует {attacker.getName()}. У цели осталось {target.getHp()} HP")
    print("Страж жив?", target.isAlive())


if __name__ == "__main__":
    main()
