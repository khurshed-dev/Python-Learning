# # employees = ["John", "Michael", "John", "David", "Michael"]
# # unique_employees = set(employees)
# # print(len(unique_employees))


# employees = {"John", "Michael", "David"}
# employees.add("James")
# employees.add("John")

# print(len(employees))


# employees = {"John", "Michael", "David"}
# employees.discard("Robert")
# print(employees)


# employees = {"John", "Michael", "David"}

# print("John" in employees)
# print("James" in employees)


employees = [
  "John",
  "Michael",
  "David",
  "John",
  "James",
  "Michael",
  "Robert"
]

unique_employees = set(employees)
print("Employees before changes:", len(unique_employees))

unique_employees.add("William")
unique_employees.remove("David")
unique_employees.discard("Thomas")

print(employees)
print(unique_employees)
print("Employees after changes:", len(unique_employees))
print("John exist:","John" in unique_employees )