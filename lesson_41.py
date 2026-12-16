# employees = {
#   "John": 6000,
#   "Michael": 8000,
#   "David": 10000
# }

# removed_salary = employees.pop("James", 0)

# print("Removed salary:", removed_salary)
# print("Total employees:", len(employees))

employees = {
  "John": 5000,
  "Michael": 7000,
  "David": 9000,
  "James": 12000
}

removed_salary = employees.pop("Michael")
william_salary = employees.pop("William", 0)

employees.update({
  "John": 6500,
  "David": 10000,
  "Robert": 8000
})

print("Orijinal employees:",employees)
print("Removed salary:",removed_salary)
print("William's salary:", william_salary)
print("Update employees:", employees)
print("Total employees:", len(employees))
print("Total salary:", sum(employees.values()))