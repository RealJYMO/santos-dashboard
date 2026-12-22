#practica 1 santos laguna

# Variables del club Santos Laguna
club_name = "Santos Laguna"
club_city = "Torreón"
club_fundation = 1983
anio_actual = 2026
goles_a_favor = 13
goles_en_contra = 13
partidos_jugados = 10
competencia = "Liga MX"

print(f"{club_name} es de {club_city}")
print(f"{club_name} tiene {anio_actual - club_fundation} años")
print(f"Diferencia de goles: {goles_a_favor - goles_en_contra}")
print(f"Goles por partido: {goles_a_favor / partidos_jugados}")
print(f"{club_name}\nLetras (con espacios): {len(club_name)}")
print(type(club_name), type(club_fundation), type(goles_a_favor / partidos_jugados))