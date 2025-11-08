from collections import UserDict
from typing import List, Optional


class Field:
    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        super().__init__(value)


class Phone(Field):
    def __init__(self, value: str):
        super().__init__(self._validate(value))

    @staticmethod
    def _validate(value: str) -> str:
        if not isinstance(value, str):
            raise TypeError("Phone number must be a string")
        digits = ''.join(ch for ch in value if ch.isdigit())
        if len(digits) != 10:
            raise ValueError("Phone number must have 10 digits")
        return value


class Record:
    def __init__(self, value):
        self.name: Name = Name(value)
        self.phones: List[Phone] = []

    def add_phone(self, phone: str | Phone) -> Phone:
        phone_instance = phone if isinstance(phone, Phone) else Phone(phone)
        self.phones.append(phone_instance)
        return phone_instance

    def remove_phone(self, phone: str | Phone) -> bool:
        phone_instance = phone if isinstance(phone, Phone) else Phone(phone)
        if phone_instance in self.phones:
            self.phones.remove(phone_instance)
            return True
        return False

    def edit_phone(self, old_phone: str | Phone, new_phone: str | Phone) -> bool:
        old_instance = old_phone if isinstance(old_phone, Phone) else Phone(old_phone)
        new_instance = new_phone if isinstance(new_phone, Phone) else Phone(new_phone)
        for i, p in enumerate(self.phones):
            if old_instance == p:
                self.phones[i] = new_instance
                return True
        return False

    def find_phone(self, phone: str | Phone) -> Optional[Phone]:
        phone_instance = phone if isinstance(phone, Phone) else Phone(phone)
        for i, p in enumerate(self.phones):
            if phone_instance == p:
                return self.phones[i]
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):

    def add_record(self, record: Record) -> None:
        if not isinstance(record, Record):
            raise TypeError("Очікувався об'єкт Record.")
        key = record.name.value
        self.data[key] = record

    def find(self, name: str) -> Optional[Record]:
        return self.data.get(name)


    def delete(self, name: str) -> bool:
        if name in self.data:
            del self.data[name]
            return True
        return False

if __name__ == "__main__":
# Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)


