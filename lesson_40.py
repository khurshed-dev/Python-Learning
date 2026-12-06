# employess = {
#   "John": 5000,
#   "Michael": 7000,
#   "david": 9000
# }
# salary = employess.get("James", 0)
# print("James salary:", salary)


# employees = {
#   "John": 5000,
#   "Michael": 7000,
#   "David": 9000
# }

# salaries = list(employees.values())

# print(salaries[2])


# employees = {
#   "John": 5000,
#   "Micahel": 7000,
#   "David": 9000
# }

# for name, salary in employees.items():
#   print(name, salary)


employees = {
  "John": 5000,
  "Michael": 7000,
  "David": 9000,
  "James": 12000
}

employees["Robert"] = 8000
employees["John"] = 6000
william_salary = employees.get("William", 0)
names = list(employees.keys())
salaries = list(employees.values())
for name, salary in employees.items():
  print(name, salary)


print(employees["Robert"])
print("willians salary:", william_salary)
print("Employess names:", names)
print("Employees salaries:", salaries)
print("Total employees:", len(employees))
print("Total salaries:", sum(employees.values()))

