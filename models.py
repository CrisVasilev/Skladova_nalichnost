class Product:

    def __init__(self, name, quantity, price):

        self.name = name
        self.quantity = quantity
        self.price = price

    def show_info(self):

        print(f"Продукт: {self.name}")
        print(f"Количество: {self.quantity}")
        print(f"Цена: {self.price:.2f} лв")

    def to_file_format(self):

        return f"{self.name},{self.quantity},{self.price}"

    def add_quantity(self, amount):

        self.quantity += amount

    def remove_quantity(self, amount):

        if amount > self.quantity:

            print("Няма достатъчна наличност!")

        else:

            self.quantity -= amount