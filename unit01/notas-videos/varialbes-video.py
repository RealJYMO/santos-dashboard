#variables

#en python se nesita poner el _ entre palabras para las variables
#ejemplo: my_variable
my_string_variable = "My string variable"
print(my_string_variable)

my_int_varialbe = 5
print(my_int_varialbe)

my_int_to_str_varialbe = str(my_int_varialbe)
print(my_int_to_str_varialbe)
print(type(my_int_to_str_varialbe))

my_bool_variable = True
print(my_bool_variable)

#concatenacion de variable en un print
print(my_string_variable, str(my_int_varialbe), my_bool_variable) #concatena las variables y las imprime
print("Este es el valor de:", my_bool_variable) #imprime el valor de la variable booleana

#algunasfunciones del sistema
print(len(my_string_variable)) #cuenta los caracteres de la variable my_string_variable

#variables en una sola linea, no es la mejor practica pero se puede hacer
name, surname, alias, age = "Jorge", "Macias", "Jymo", 20 #asignacion multiple de variables en una sola linea
print("mi nombre es", name, surname, "aunque tambien me conocen como", alias, "y tengo", age, "anios")

#entrada de datos por el usuario
name = input("Ingrese su nombre: ") 
age = input("Ingrese su edad: ")
print(name)
print(age)

# cambiamos su tipo
name = 35
age = "Jorge"
print(name)
print(age)

#forzamos el tipo?
adress: str = "mi direccion"
adress = 32
print(type(adress))