def greet():
    print("welcome to  the expense tracker")
greet()

try:
    expense_1  =  input("enter your expense catagory")
    expense_amount1 = float(input("enter your expense 1 amount")    )
    expense_2 = input("enter your expense 2")
    expense_amount2 = float(input("enter your expense 2 amount")    )
    expense_3 = input("enter your expense 3")
    expense_amount3 = float(input("enter your expense 3 amount")    )
    budjet= int(input("enter your budjet"))

except ValueError:
    print(" please enter a valid input")
def total():
    add = expense_amount1+expense_amount2+expense_amount3
    return(add)

total_value= total()
def average():
    average = total_value/3
    return(average)
average_value = average()
def check_budjet():
    if total_value>budjet:
        print(" the expense is exeeding the  budjet")
    else:
        print("the total is  less than the budjet hense the expense is under control")
print(expense_1, ":", expense_amount1)
print(expense_2, ":", expense_amount2)
print(expense_3, ":", expense_amount3)
check_budjet ()
print("total expense:", total_value)
print(" average expense:",average_value)

def  thank():
    print(" thank you for using our expense tracker")
thank()
