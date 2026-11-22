# team_a = {"John", "Michael", "David"}
# team_b = {"David", "James", "Robert"}

# all_employees = team_a.union(team_b)

# print("Total unique employees:", len(all_employees))



# team_a = {"John", "Michael","David", "James"}
# team_b = {"David", "James", "Robert"}

# result = team_a.difference(team_b)

# print("Only in team A:", result )



# team_a = {"John", "Michael", "David"}
# team_b ={"David", "James", "Robert"}

# result_1 = team_a.union(team_b)
# result_2 = team_a.intersection(team_b)
# result_3 = team_a.difference(team_b)

# print(len(result_1))
# print(len(result_2))
# print(len(result_3))


team_a = {"John", "Michael", "David", "James"}
team_b = {"David", "James", "Robert", "William"}

union_employees = team_a.union(team_b)
general_employees = team_a.intersection(team_b)
find_employees_in_team_A = team_a.difference(team_b)
find_employees_in_team_B = team_b.difference(team_a)
find_employee_in_a_specific_team = team_a.symmetric_difference(team_b)




print(len(union_employees))
print(len(general_employees))
print(len(find_employees_in_team_A))
print(len(find_employees_in_team_B))
print(len(find_employee_in_a_specific_team))