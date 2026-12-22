# Santos Dashboard ⚽

Proyecto para aprender Python desde cero, usando datos del club **Santos Laguna** (Torreón, Liga MX) como tema de práctica. La idea es avanzar unidad por unidad hasta construir un dashboard con estadísticas del equipo.

## Estructura

```
santos-dashboard/
├── unit01/                 # Unidad 1: fundamentos de Python
│   ├── hola.py             # Primer programa: imprime un saludo y la versión de Python
│   ├── variables.py        # Práctica 1: variables con datos del Santos Laguna
│   └── notas-videos/       # Apuntes y ejemplos de los videos del curso
│       ├── varialbes-video.py
│       ├── strings-video.py
│       ├── listas-video.py
│       └── diccionario-video.py
└── README.md
```

## Avance

| Unidad | Tema | Estado |
| ------ | ---- | ------ |
| 01 | Variables, tipos de datos, strings, listas y diccionarios | En curso |

### Unidad 01

- **hola.py**: primer programa en Python.
- **variables.py**: guarda datos del club (nombre, ciudad, año de fundación, goles, partidos) y calcula:
  - la edad del club,
  - la diferencia de goles,
  - el promedio de goles por partido,
  - el número de letras del nombre del club,
  - los tipos de datos de las variables.
- **notas-videos/**: apuntes sobre variables, strings (concatenación, saltos de línea, formateo con `%`, `.format()` y f-strings), listas y diccionarios.

## Cómo ejecutarlo

Requisitos: Python 3.

```bash
git clone https://github.com/RealJYMO/santos-dashboard.git
cd santos-dashboard

# (opcional) crear un entorno virtual
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS / Linux

python unit01/hola.py
python unit01/variables.py
```

## Autor

Jorge Macías ([@RealJYMO](https://github.com/RealJYMO))
