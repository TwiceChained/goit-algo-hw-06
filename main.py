from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)



class Name(Field):
    # реалізація класу
		pass



class Phone(Field):
    def __init__(self,value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Incorrect phone number format. Number should be 10 digits long")
        super().__init__(value)



class Record:
    def __init__(self, name):
        self.name = Name(name) # об’єкт Name.
        self.phones = [] # список об’єктів Phone.


    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)


    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone    
        return None 


    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number) 
        if phone:
            self.phones.remove(phone)


    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if not phone: 
                raise ValueError("Old phone not found")
        validated = Phone(new_phone)
        phone.value = validated.value 


    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(phone.value for phone in self.phones)}"



class AddressBook(UserDict):
    def add_record(self, record : Record):
        self.data[record.name.value] = record 

    def find(self, name_str):
        return self.data.get(name_str)

    def delete(self, name_str):
        if name_str in self.data:
            del self.data[name_str]
    
    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())



if __name__ == '__main__':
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
     
    print(book)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

    # Видалення запису Jane
    book.delete("Jane")