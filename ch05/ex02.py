# (1) 클래스와 객체
class Person:
    """사람을 나타내는 클래스"""
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"안녕하세요, 제 이름은 {self.name}이고 {self.age}살입니다.")


# (2) 생성자
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def info(self):
        return f"자동차 브랜드: {self.brand}, 모델: {self.model}"


# (3) 속성과 메서드
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(f"{self.name}가 소리를 냅니다.")


# (4) 클래스 변수와 인스턴스 변수
class Circle:
    pi = 3.14  # 클래스 변수
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return Circle.pi * self.radius ** 2


# (5) 상속
class Dog(Animal):
    def speak(self):
        print(f"{self.name}가 멍멍 짖습니다.")


# (6) 캡슐화
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
    def get_balance(self):
        return self.__balance


# (7) 클래스 활용 예제
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def info(self):
        return f"책 제목: {self.title}, 저자: {self.author}, 페이지 수: {self.pages}"


if __name__ == "__main__":
    # (1) Person
    p1 = Person("초연", 25)
    p2 = Person("기태", 22)
    p1.introduce()
    p2.introduce()

    # (2) Car
    car1 = Car("Hyundai", "Sonata")
    print(car1.info())

    # (3) Animal
    a = Animal("사자")
    a.speak()

    # (4) Circle
    c1 = Circle(5)
    print("원의 넓이:", c1.area())

    # (5) Dog (상속)
    dog = Dog("바둑이")
    dog.speak()

    # (6) BankAccount
    account = BankAccount("초연", 1000)
    account.deposit(500)
    print("계좌 잔액:", account.get_balance())

    # (7) Book
    book = Book("파이썬 기초", "김기태", 300)
    print(book.info())