
income = input('monthly income? ')
income = float(income)

number = input('number of expenses? ')
number = int(number)

total = 0

for e in range(number):
    name = input('expense name? ')
    amount = input('amount for ' + name + '? ')
    amount = float(amount)
    total += amount

left = income - total

print('Income:   ', income)
print('Expenses: ', total)
print('Left over:', left)

if left < 0:
    print('You are over budget!')