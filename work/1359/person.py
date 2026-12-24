class Person:
    """Имя и возраст одного человека."""

    def __init__(self, name, age):
        # Проверяем типы до сохранения атрибутов.
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя")
        if type(age) is not int or age < 0:
            raise ValueError("Возраст")
        self.name = name.strip()
        self.age = age

    def greet(self):
        """Вывести персональное приветствие."""
        print(f"Привет, {self.name}!")

    def get_info(self):
        """Показать оба поля в заданном формате."""
        print(f"Имя: {self.name}, Возраст: {self.age}")


if __name__ == "__main__":
    # Проверяем оба метода на одном экземпляре.
    visitor = Person("Лида", 24)
    visitor.greet()
    visitor.get_info()
