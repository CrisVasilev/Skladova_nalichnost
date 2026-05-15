from models import Product
from colorama import Fore, Style, init

init(autoreset=True)

products = []

FILE_NAME = "products.txt"


def load_products():

    try:

        with open(FILE_NAME, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                data = line.split(",")

                if len(data) == 3:

                    name = data[0]
                    quantity = int(data[1])
                    price = float(data[2])

                    product = Product(name, quantity, price)

                    products.append(product)

    except FileNotFoundError:

        print(Fore.RED + "Файлът не съществува!")


def save_products():

    with open(FILE_NAME, "w", encoding="utf-8") as file:

        for product in products:

            file.write(product.to_file_format() + "\n")


def add_product():

    name = input("Въведи име на продукт: ")

    quantity = int(input("Въведи количество: "))

    price = float(input("Въведи цена: "))

    product = Product(name, quantity, price)

    products.append(product)

    save_products()

    print(Fore.GREEN + "Продуктът е добавен успешно!")


def show_products():

    if len(products) == 0:

        print(Fore.RED + "Няма продукти!")

    else:

        print(Fore.CYAN + "\nСПИСЪК С ПРОДУКТИ:\n")

        for product in products:

            print("--------------------")

            product.show_info()


def search_product():

    search_name = input("Въведи продукт за търсене: ")

    found = False

    for product in products:

        if product.name.lower() == search_name.lower():

            print(Fore.YELLOW + "\nПродуктът е намерен:\n")

            product.show_info()

            found = True

    if not found:

        print(Fore.RED + "Продуктът не е намерен!")


load_products()

while True:

    print(Fore.BLUE + "\n====== СКЛАД ======")

    print("1. Добави продукт")
    print("2. Покажи продукти")
    print("3. Търси продукт")
    print("4. Изход")

    choice = input("Избери опция: ")

    if choice == "1":

        add_product()

    elif choice == "2":

        show_products()

    elif choice == "3":

        search_product()

    elif choice == "4":

        print(Fore.GREEN + "Изход от програмата.")

        break

    else:

        print(Fore.RED + "Невалиден избор!")