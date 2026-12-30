# Una ferretería está comenzando a digitalizar su inventario y necesita registrar sus productos mediante la consola

# Al usuario se le solicita la siguiente información

product_code = input("Código del producto: ")
product_name = input("Nombre del producto: ")
brand = input("Marca: ")
purchase_price = int(input("Precio de compra: "))
selling_price = int(input("Precio de venta: "))
items_available = int(input("Cantidad disponible: "))
weight_kg = float(input("Peso en kilogramos: "))

print("Código del producto:", product_code)
print("Nombre del producto:", product_name)
print("Marca:", brand)
print("Precio de compra:", purchase_price)
print("Precio de venta:", selling_price)
print("Cantidad disponible:", items_available)
print("Peso en kilogramos:", weight_kg)

print(type(product_code))
print(type(product_name))
print(type(brand))
print(type(purchase_price))
print(type(selling_price))
print(type(items_available))
print(type(weight_kg))
