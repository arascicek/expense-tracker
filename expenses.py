class Expenses:
    def __init__(self):
        self.expenses = []
        self.item = ""
        self.price = 0
        self.my_tuple =()
        self.total = 0

    def spending(self):
        self.item = input("Enter the name of the item you purchased: ")
        self.price = float(input(f"Enter how much did you spend on {self.item}: $  "))
        self.my_tuple = (self.item, self.price)
        self.expenses.append(self.my_tuple)
        self.total += self.price

    def write_expenses(self):
        with open("expenses.txt","a",encoding = "utf-8") as f:
            f.write(str(self.my_tuple)+ "\n")

    def get_total(self):
        print(f"Total expenses: ${self.total}")

    def read_file(self):
        with open("./expenses.txt","r",encoding="utf-8") as f:
            print(f.read())

