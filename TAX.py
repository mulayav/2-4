# input statements
salary = float(input())
numDependents = float(input())

# calculate taxes here
statetax = salary * 0.065
federaltax = salary * 0.28
depdedentDeduction = numDependents * (salary * 0.025)
totalWithholding = statetax + federaltax + depdedentDeduction
takeHomePay = salary - totalWithholding

# output statements

print("State Tax: $" + str(statetax))
print("Federal Tax: $" + str(federaltax))
print("Dependents: $" + str(depdedentDeduction))
print("Take Home Pay" + str(takeHomePay))
print("Salary: $" + str(salary))
print("Take Home Pay: $" + str(takeHomePay))