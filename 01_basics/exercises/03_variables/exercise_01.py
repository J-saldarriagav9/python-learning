# Registro de un empleado 

# Una empresa necesita almacenar la información básica de sus empleados para un futuro sistema de gestión humana.

# Necesitamos crear variables que contengan distintos datos.

name = input("Nombre: ")
last_name = input("Apellido: ")
age = int(input("Edad: "))
height = float(input("Estatura en metros: "))
salary = int(input("Salario mensual: "))
job_title = input("Cargo: ")
is_active = (input("Estado laboral: ")) == "si"

print("Nombre:", name)
print("Apellido:", last_name)
print("Edad:", age)
print("Estatura:", height)
print("Salario:", salary)
print("Cargo:", job_title)
print("Estado laboral:", is_active)

print(type(name))
print(type(last_name))
print(type(age))
print(type(height))
print(type(salary))
print(type(job_title))
print(type(is_active))