print("\n--- Initial data ---")

branch_medellin = 15000000
branch_bogota = 28000000
branch_cali = 12000000

print(branch_medellin)
print(branch_bogota)
print(branch_cali)

print("\n--- Transformed values ---")

temp = branch_medellin
branch_medellin = branch_cali
branch_cali = branch_bogota
branch_bogota = temp

print(branch_medellin)
print(branch_bogota)
print(branch_cali)

print("\n--- Transformed values (solution b) ---")

branch_medellin = 15000000
branch_bogota = 28000000
branch_cali = 12000000

branch_medellin, branch_bogota, branch_cali = branch_cali, branch_medellin, branch_bogota

print(branch_medellin)
print(branch_bogota)
print(branch_cali)