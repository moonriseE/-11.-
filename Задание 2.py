
import collections

# Инициализируем базу данных питомцев
pets = {
    1: {"Мухтар": {"Вид питомца": "Собака", "Возраст питомца": 9, "Имя владельца": "Павел"}},
    2: {"Каа": {"Вид питомца": "желторотый питон", "Возраст питомца": 19, "Имя владельца": "Саша"}}
}
def get_pet(ID):
    """
    Получает информацию о питомце по ID.
    Если питомец с таким ID не найден — возвращает False.
    """
    return pets[ID] if ID in pets.keys() else False
def get_suffix(age):
    """
    Возвращает правильный суффикс для возраста: «год», «года» или «лет».
    """
    if 5 <= age % 100 <= 20:
        return "лет"
    elif age % 10 == 1:
        return "год"
    elif 2 <= age % 10 <= 4:
        return "года"
    else:
        return "лет"
def pets_list():
    """
    Выводит информацию обо всех питомцах в базе данных.
    """
    for ID, pet_data in pets.items():
        for name, details in pet_data.items():
            suffix = get_suffix(details["Возраст питомца"])
            print(f"Это {details['Вид питомца']} по кличке \"{name}\". "
                  f"Возраст питомца: {details['Возраст питомца']} {suffix}. "
                  f"Имя владельца: {details['Имя владельца']}")
def create():
    """
    Создаёт новую запись о питомце и добавляет её в базу данных.
    Идентификатор записи увеличивается на 1 относительно последнего.
    """
    # Находим последний идентификатор
    last = collections.deque(pets, maxlen=1)
    new_ID = last + 1

    # Запрашиваем данные о новом питомце
    pet_name = input("Введите кличку питомца: ")
    pet_type = input("Введите вид питомца: ")
    pet_age = int(input("Введите возраст питомца: "))
    owner_name = input("Введите имя владельца: ")

    # Создаём новую запись и добавляем в базу
    pets[new_ID] = {pet_name: {"Вид питомца": pet_type, "Возраст питомца": pet_age, "Имя владельца": owner_name}}
    print(f"Питомец {pet_name} добавлен с ID {new_ID}.")
def read():
    """
    Отображает информацию о запрашиваемом питомце.
    """
    ID = int(input("Введите ID питомца: "))
    pet_data = get_pet(ID)

    if pet_data:
        for name, details in pet_data.items():
            suffix = get_suffix(details["Возраст питомца"])
            print(f"Это {details['Вид питомца']} по кличке \"{name}\". "
                  f"Возраст питомца: {details['Возраст питомца']} {suffix}. "
                  f"Имя владельца: {details['Имя владельца']}")
    else:
        print("Питомец с таким ID не найден.")
def update():
    """
    Обновляет информацию об указанном питомце.
    """
    ID = int(input("Введите ID питомца для обновления: "))
    pet_data = get_pet(ID)

    if pet_data:
        for name, details in pet_data.items():
            print(f"Текущая информация: {details}")
            details["Вид питомца"] = input(f"Новый вид питомца (сейчас: {details['Вид питомца']}): ") or details["Вид питомца"]
            details["Возраст питомца"] = int(input(f"Новый возраст питомца (сейчас: {details['Возраст питомца']}): ") or str(details["Возраст питомца"]))
            details["Имя владельца"] = input(f"Новое имя владельца (сейчас: {details['Имя владельца']}): ") or details["Имя владельца"]
        print("Информация обновлена.")
    else:
        print("Питомец с таким ID не найден.")
def delete():
    """
    Удаляет запись о существующем питомце.
    """
    ID = int(input("Введите ID питомца для удаления: "))
    if ID in pets:
        removed_pet = list(pets[ID].keys())
        del pets[ID]
        print(f"Питомец {removed_pet} с ID {ID} удалён.")
    else:
        print("Питомец с таким ID не найден.")
def main():
    """
    Основной цикл программы с обработкой команд пользователя.
    """
    while True:
        command = input("\nВведите команду (create, read, update, delete, list, stop): ").lower()

        if command == 'create':
            create()
        elif command == 'read':
            read()
        elif command == 'update':
            update()
        elif command == 'delete':
            delete()
        elif command == 'list':
            pets_list()
        elif command == 'stop':
            print("Работа программы завершена.")
            break
        else:
            print("Неверная команда. Пожалуйста, введите одну из: create, read, update, delete, list, stop.")

# Запуск программы
if __name__ == "__main__":
    main()

