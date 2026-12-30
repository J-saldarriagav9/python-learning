#Variables

my_string_variable = "My String variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_bool_variable = False
print(my_bool_variable)

#Concatenación de variables en un print
print(my_string_variable, my_int_variable, my_bool_variable)
print("Este es el valor de:", my_bool_variable)

#Algunas funciones del sistema 
print(len(my_string_variable)) #Muestra el largo de la variable, es decir, el resultado de esta es 18 porque la cadena de texto tiene esa cantidad de caracteres

#Variables de una sola linea 
name, surname, alias, age = "Juan", "Saldarriaga", "Beto - Puente", 24
print("Me llamo:", name, surname, ". Mi edad es:", age, ". Y mi alias es:", alias) # Aunque se puede hacer, quizá no es una muy buena práctica

#Inputs

primer_nombre = input("Cual es tu nombre: ")
edad = input("Cuantos años tienes?")

print(primer_nombre)
print(edad)

#Recordemos que Python es un lenguaje que no es fuertemente tipado, entonces podemos cambiar el tipo de dato definido en un principio como x tipo a un z tipo

address: str = "Mi dirección"
address = 32
print(type(address))