#!/bin/python3

# Task 1: ask for the monthly income
def get_income():
    income = input('monthly income? ')
    return float(income)


# Task 2: ask for each expense and add them up
def get_expenses(number):
    total = 0
    for e in range(number):
        name = input('expense name? ')
        amount = input('amount for ' + name + '? ')
        total += float(amount)
    return total


# Task 3: subtract the expenses from the income
def calculate_left(income, total):
    return income - total


# Main program: calls the three functions
income = get_income()

number = input('number of expenses? ')
number = int(number)

total = get_expenses(number)
left = calculate_left(income, total)

print('Income:   ', income)
print('Expenses: ', total)
print('Left over:', left)

if left < 0:
    print('You are over budget!')