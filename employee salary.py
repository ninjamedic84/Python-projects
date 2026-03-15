#Function to calculate an employee’s wage

#Input a number, save as employee_Wage
employee_wage = int(input('Enter the employee wage: '))

#Input a second number, save as employee_Hours
employee_hours = int(input('Enter the employee hours: '))

#If employee_Hours are less than or equal to 40 then multiply by employee_wage and get result
if employee_hours <= 40:
    employee_paycheck =  employee_wage * employee_hours

#Elif employee_Hours are greater than 40, subtract 40 from number to get result save as otHours
elif employee_hours > 40:
    ot_hours = employee_hours - 40

#To find ot wage divide employee_Wage by 2
ot_wage = employee_wage / 2

#Then compute wage (employee_hours * employee_wage) + (otHours * otWage) to get result save as employee_paycheck
if employee_hours > 40:
    employee_paycheck = (employee_wage * employee_hours) + (ot_hours * ot_wage)

#Print result
print(f'Employee weekly paycheck: {employee_paycheck:.2f}')

input('Press Enter to exit.')