# Datos originales dados por chat
print("\n--- Original data types ---")
customer_id = "00045821"
customer_name = "Carlos Martinez"
customer_age = "35"
account_balance = "4589732.50"
number_of_products = "4"
credit_score = "785"
is_active = "False"

# Tipos de variables
print("\n--- Transformed values ---")
print(type(customer_id))
print(type(customer_name))
print(type(customer_age))
print(type(account_balance))
print(type(number_of_products))
print(type(credit_score))
print(type(is_active))

# Conversión de las variables necesarias
customer_age = int(customer_age)
account_balance = float(account_balance)
number_of_products = int(number_of_products)
credit_score = int(credit_score)
is_active = is_active == "True"

# Datos después de la conversión
print("\n--- Final data types ---")
print(type(customer_id))
print(type(customer_name))
print(type(customer_age))
print(type(account_balance))
print(type(number_of_products))
print(type(credit_score))
print(type(is_active))

print(customer_id)
print(customer_name)
print(customer_age)
print(account_balance)
print(number_of_products)
print(credit_score)
print(is_active)