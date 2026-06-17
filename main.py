from expenses import Expenses

expense = Expenses()
keep_going = True
while keep_going:
    expense.spending()
    expense.write_expenses()
    stop = input("Please enter 'n' to stop adding items,hit anything else if you want to keep adding: ").lower()
    if stop == "n":
        keep_going =False

print("Here is the expenses from your file ")
expense.read_file()
expense.get_total()






