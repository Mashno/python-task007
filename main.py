from pathlib import Path


def load_catalog(filename):
    catalog = {}
    try:
        with open(filename, encoding="utf-8") as file:
            for number, line in enumerate(file, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    book_id, title, price, quantity = line.split(";")
                    book_id = int(book_id)
                    price = int(price)
                    quantity = int(quantity)
                    if book_id < 1 or book_id in catalog or not title.strip():
                        raise ValueError
                    if price <= 0 or quantity < 0:
                        raise ValueError
                except ValueError:
                    print(f"Строка {number} пропущена: неверные данные.")
                    continue
                catalog[book_id] = (title, price, quantity)
    except FileNotFoundError:
        print("Файл catalog.txt не найден. Каталог пока пуст.")
    except OSError as error:
        print("Не удалось прочитать каталог:", error)
    else:
        print(f"Файл catalog.txt загружен. Книг в каталоге: {len(catalog)}")
    return catalog


def save_catalog(filename, catalog):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for book_id in sorted(catalog):
                title, price, quantity = catalog[book_id]
                file.write(f"{book_id};{title};{price};{quantity}\n")
    except OSError as error:
        print("Не удалось сохранить каталог:", error)
        return False

    print("Каталог сохранён в файл catalog.txt.")
    return True


def print_catalog(catalog):
    if not catalog:
        print("Каталог пуст.")
        return

    print("\nКаталог:")
    for book_id in sorted(catalog):
        title, price, quantity = catalog[book_id]
        if quantity == 0:
            stock = "нет в наличии"
        else:
            stock = f"остаток: {quantity}"
        print(f"{book_id}. {title} — {price} руб., {stock}")


def add_book(catalog):
    try:
        book_id = int(input("ID новой книги: "))
        if book_id < 1 or book_id in catalog:
            print("ID должен быть положительным и свободным.")
            return False
    except ValueError:
        print("ID должен быть целым числом.")
        return False

    title = input("Название: ").strip()
    if not title or ";" in title:
        print("Введите название без точки с запятой.")
        return False

    try:
        price = int(input("Цена: "))
        quantity = int(input("Количество: "))
    except ValueError:
        print("Цена и количество должны быть целыми числами.")
        return False

    if price <= 0 or quantity < 0:
        print("Цена должна быть больше нуля, а количество — не меньше нуля.")
        return False

    catalog[book_id] = (title, price, quantity)
    print(f"Книга «{title}» добавлена.")
    return True


def delete_book(catalog):
    try:
        book_id = int(input("ID книги: "))
    except ValueError:
        print("ID должен быть целым числом.")
        return False
    if book_id not in catalog:
        print("Книги с таким ID нет.")
        return False

    title, price, quantity = catalog.pop(book_id)
    print(f"Книга «{title}» удалена.")
    return True


def change_price(catalog):
    try:
        book_id = int(input("ID книги: "))
    except ValueError:
        print("ID должен быть целым числом.")
        return False
    if book_id not in catalog:
        print("Книги с таким ID нет.")
        return False

    try:
        price = int(input("Новая цена: "))
    except ValueError:
        print("Цена должна быть целым числом.")
        return False
    if price <= 0:
        print("Цена должна быть больше нуля.")
        return False

    title, old_price, quantity = catalog[book_id]
    catalog[book_id] = (title, price, quantity)
    print(f"Цена книги «{title}» изменена на {price} руб.")
    return True


def change_quantity(catalog):
    try:
        book_id = int(input("ID книги: "))
    except ValueError:
        print("ID должен быть целым числом.")
        return False
    if book_id not in catalog:
        print("Книги с таким ID нет.")
        return False

    try:
        quantity = int(input("Новое количество: "))
    except ValueError:
        print("Количество должно быть целым числом.")
        return False
    if quantity < 0:
        print("Количество не может быть отрицательным.")
        return False

    title, price, old_quantity = catalog[book_id]
    catalog[book_id] = (title, price, quantity)
    print(f"Количество экземпляров книги «{title}» изменено: {quantity}.")
    return True


def run_menu(filename, catalog):
    print("\nМеню:")
    print("1 — показать каталог")
    print("2 — добавить книгу")
    print("3 — удалить книгу")
    print("4 — изменить цену")
    print("5 — изменить количество")
    print("0 — сохранить и выйти")

    while True:
        try:
            choice = int(input("\nВыберите пункт: "))
            if not 0 <= choice <= 5:
                raise ValueError
        except ValueError:
            print("Выберите пункт от 0 до 5.")
            continue

        if choice == 1:
            print_catalog(catalog)
        elif choice == 2:
            add_book(catalog)
        elif choice == 3:
            delete_book(catalog)
        elif choice == 4:
            change_price(catalog)
        elif choice == 5:
            change_quantity(catalog)
        elif save_catalog(filename, catalog):
            print("До свидания!")
            break


def main():
    filename = Path(__file__).with_name("catalog.txt")
    catalog = load_catalog(filename)
    run_menu(filename, catalog)


if __name__ == "__main__":
    main()
