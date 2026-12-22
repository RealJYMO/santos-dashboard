#strings

my_string = "Hello, World!"
my_other_string = 'Hello again!'

print(len(my_string))
print(len(my_other_string))

print(my_string + " " + my_other_string) #concatenacion de strings

my_new_line_string = "este en un estring\ncon salto de linea" #string con salto de linea
print(my_new_line_string)

my_tab_string = "\teste es un string con tabulaciom" #string con tabulacion "tab"
print(my_tab_string)

my_scape_string = "\tEste es un string \n escapado" #string con tabulacion y salto de linea
print(my_scape_string)

#formateo

name, surname, age = "Jorge", "Macias", 20

print("mi nombre es %s %s y mi edad es %d" % (name,surname,age)) #formateo con el operador %
print("mi nombre es {} {} y mi edad es {}".format(name,surname,age)) #formateo con el metodo format
print(f"mi nombre es {name} {surname} y mi edad es {age}")

#desempaquetado de caracteres
language = "python"
a, b, c, d, e, f = language
print(a)
print(e)

#division

language_slice = language[1:3]
print(language_slice)

language_slice = language[1:]
print(language_slice)

language_slice = language[-2]
print(language_slice)

language_slice = language[0:6:4]
print(language_slice)

#reverse

reversed_lenguage = language[::-1]
print(reversed_lenguage)

#metodos o funciones

print(language.capitalize())
print(language.upper())
print(language.lower())
print(language.count("t"))
print(language.isnumeric())
print("1".isnumeric())
print(language.lower().isupper())
print(language.find("t")) #devuelve el indice de la primera ocurrencia del caracter "t"

