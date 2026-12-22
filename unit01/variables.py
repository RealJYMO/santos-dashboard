#practica 1 santos laguna

# Variables del club Santos Laguna
club_name = "Santos Laguna" # Nombre del club
club_city = "Torreón" # Ciudad del club
club_fundation = 1983 # Año de fundación del club
anio_actual = 2026 # Año actual
goles_a_favor = 13 # Goles a favor del club
goles_en_contra = 13 # Goles en contra del club
partidos_jugados = 10 # Partidos jugados por el club
competencia = "Liga MX" # Competencia en la que participa el club

# Impresión de información del club
print(f"{club_name} es de {club_city}") # Imprime el nombre del club y su ciudad de origen
print(f"{club_name} tiene {anio_actual - club_fundation} años") # Imprime la edad del club
print(f"Diferencia de goles: {goles_a_favor - goles_en_contra}") # Imprime la diferencia de goles
print(f"Goles por partido: {goles_a_favor / partidos_jugados}") # Imprime el promedio de goles por partido
print(f"{club_name}\nLetras (con espacios): {len(club_name)}") # Imprime el nombre del club y la cantidad de letras
print(type(club_name), type(club_fundation), type(goles_a_favor / partidos_jugados)) # Imprime los tipos de datos de las variables