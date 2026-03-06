import re

# Plantillas de contenido
python_lessons = [
    {
        "id": "py-lesson-1",
        "title": "1. Introducción y Variables",
        "desc": "Las variables son como las taquillas del vestuario: guardan información con un nombre para poder usarla luego. En el análisis, guardamos nombres de equipos, fechas o estadísticas.",
        "code": "# Asignación de variables\nequipo_local = 'Real Madrid'\nequipo_visitante = 'Barcelona'\ngoles_local = 2\ngoles_visitante = 1\n\nprint(f\"Resultado final: {equipo_local} {goles_local} - {goles_visitante} {equipo_visitante}\")",
        "takeaway": "Usa nombres de variables claros (snake_case) para recordar qué datos guardas."
    },
    {
        "id": "py-lesson-2",
        "title": "2. Tipos de Datos Básicos",
        "desc": "Representan la naturaleza de nuestra información. Usamos textos (strings) para nombres, enteros (int) para goles, decimales (float) para promedios y booleanos (bool) para estados como 'lesionado'.",
        "code": "nombre_jugador = 'Vinicius Jr'  # str\nedad = 23                       # int\npromedio_goles_partido = 0.65   # float\nestatus_lesionado = False       # bool\n\nprint(f\"{nombre_jugador} ({edad} años). Promedio: {promedio_goles_partido}. Lesionado: {estatus_lesionado}\")",
        "takeaway": "Saber el tipo de dato es clave. No puedes sumar un texto (str) con un número (int)."
    },
    {
        "id": "py-lesson-3",
        "title": "3. Operadores y Expresiones",
        "desc": "Calculamos métricas usando matemáticas y comparamos rendimientos usando lógica.",
        "code": "goles_favor = 45\ngoles_contra = 20\ndiferencia_goles = goles_favor - goles_contra\n\n# Comparación\ntiene_balance_positivo = diferencia_goles > 0\n\nprint(f\"Diferencia de goles: {diferencia_goles}\")\nprint(f\"¿Balance positivo?: {tiene_balance_positivo}\")",
        "takeaway": "Los operadores relacionales (>, <, ==) siempre devuelven un booleano (True o False)."
    },
    {
        "id": "py-lesson-4",
        "title": "4. Estructuras Condicionales (if/elif/else)",
        "desc": "Tomamos decisiones en el código basadas en los datos. Por ejemplo, clasificar qué competición juega un equipo según su posición final.",
        "code": "posicion = 3\n\nif posicion <= 4:\n    print('Clasificado a Champions League 🏆')\nelif posicion <= 6:\n    print('Clasificado a Europa League 🌍')\nelse:\n    print('Fuera de puestos europeos')\n",
        "takeaway": "El orden importa. Python evalúa las condiciones de arriba hacia abajo y ejecuta solo la primera que sea verdadera."
    },
    {
        "id": "py-lesson-5",
        "title": "5. Bucles (while, for)",
        "desc": "Permiten repetir acciones. Repasamos todos los partidos de una jornada de forma automática.",
        "code": "# Bucle de iteración simple (rango)\nprint(\"Simulación de penaltis:\")\nfor tiro in range(1, 6):\n    if tiro % 2 == 0:\n        print(f\"Tiro {tiro}: ¡GOL! ⚽\")\n    else:\n        print(f\"Tiro {tiro}: Fallado ❌\")",
        "takeaway": "El bucle 'for' es perfecto cuando sabes cuántas veces repetir. Funciona genial con 'range()'."
    },
    {
        "id": "py-lesson-6",
        "title": "6. Listas (Estructuras de datos)",
        "desc": "Imagina que tienes la alineación de tu equipo. Las listas te permiten almacenar múltiples elementos en una sola variable, y los bucles for iterar sobre ellos. Además, podemos usar if para buscar perfiles específicos.",
        "code": "# Lista de jugadores (Nombre, Posición, Rating)\nplantilla = [\n    ('Oblak', 'POR', 89),\n    ('Griezmann', 'DEL', 88),\n    ('Koke', 'MED', 84),\n    ('Llorente', 'MED', 85)\n]\n\n# Buscar jugadores destacados (Rating > 85)\nprint('Jugadores top:')\nfor jugador in plantilla:\n    nombre, posicion, rating = jugador\n    if rating > 85:\n        print(f'- {nombre} es {posicion} estrella.')",
        "takeaway": "Las listas [] son mutables y guardan múltiples elementos."
    },
    {
        "id": "py-lesson-7",
        "title": "7. Diccionarios",
        "desc": "Almacenan datos en formato clave:valor (ej. 'jugador': goles). Son ideales para guardar estadísticas tabulares fácilmente accesibles.",
        "code": "# Rendimiento goleador\ngoles_equipo = {'Morata': 15, 'Griezmann': 16, 'Correa': 8}\n\n# Añadir un nuevo dato\ngoles_equipo['Depay'] = 5\n\nprint(f\"Goles de Griezmann: {goles_equipo['Griezmann']}\")",
        "takeaway": "Acceso ultrarrápido a los datos usando su 'clave'."
    },
    {
        "id": "py-lesson-8",
        "title": "8. Tuplas y Conjuntos",
        "desc": "Las tuplas son como listas pero no se pueden modificar (inmutables), ideales para coordenadas de pases. Los conjuntos (set) son colecciones sin elementos repetidos, perfectos para ver las nacionalidades únicas en una plantilla.",
        "code": "# Tupla (No se puede cambiar)\ncoordenada_falta = (25.5, 40.2)\n\n# Conjunto (Elimina duplicados automágicamente)\nnacionalidades = {'ESP', 'FRA', 'ARG', 'ESP', 'ARG', 'BRA'}\nprint(f\"Nacionalidades únicas: {nacionalidades}\")",
        "takeaway": "Usa tuplas () para proteger datos que no deben alterarse. Usa conjuntos {} para filtros rápidos de valores únicos."
    },
    {
        "id": "py-lesson-9",
        "title": "9. Funciones (def)",
        "desc": "Las funciones agrupan un conjunto de códigos para realizar una tarea particular. Al envolver nuestra lógica en funciones, creamos herramientas reutilizables, como un sistema de scouting automático.",
        "code": "def calcular_puntos(victorias, empates):\n    puntos_v = victorias * 3\n    puntos_e = empates * 1\n    total_puntos = puntos_v + puntos_e\n    return total_puntos\n\nprint(f\"Puntos Atleti: {calcular_puntos(15, 4)}\")",
        "takeaway": "Usa el parámetro 'return' para escupir un resultado, y no solo imprimirlo."
    },
    {
        "id": "py-lesson-10",
        "title": "10. Manejo de Archivos Básicos",
        "desc": "Los datos deportivos no están en el código, sino en archivos como CSV o JSON. Leerlos y guardar nuestros modelos y predicciones es vital.",
        "code": "# Ejemplo de escritura de archivo en Python\nwith open('alineacion.txt', 'w') as archivo:\n    archivo.write('1. Unai Simón\\n')\n    archivo.write('2. Carvajal\\n')\n    archivo.write('3. Laporte\\n')\n\n# ¡Simulación!\nprint('Archivo guardado exitosamente: alineacion.txt')",
        "takeaway": "La palabra clave 'with' asegura que el archivo se cierre correctamente al terminar, protegiendo tus datos deportivos."
    }
]

sql_lessons = [
    {
        "id": "sql-lesson-1",
        "title": "1. Bases de Datos Relacionales",
        "desc": "Los datos en SQL viven estructurados en Tablas (formadas por filas y columnas). En fútbol, tendrías una tabla de Jugadores, otra de Equipos y otra de Partidos, comunicándose entre ellas.",
        "code": "-- Concepto (no código ejecutable puro, sino mentalidad)\n-- TABLA EQUIPOS\n-- id | nombre     | ciudad\n-- 1  | Atleti     | Madrid\n-- 2  | Real Betis | Sevilla",
        "takeaway": "Piensa en hojas de Excel interconectadas. Cada fila es un registro, cada columna es un atributo."
    },
    {
        "id": "sql-lesson-2",
        "title": "2. DDL: CREATE TABLE",
        "desc": "El lenguaje de definición de datos (DDL) es el arquitecto. Define la estructura antes de que entren los datos, asegurando que un 'gol' sea siempre un número.",
        "code": "CREATE TABLE jugadores (\n    id INT PRIMARY KEY,\n    nombre VARCHAR(100),\n    equipo_id INT,\n    goles INT,\n    posicion VARCHAR(3)\n);\n\n-- Crea el esqueleto para guardar nuestro talento.",
        "takeaway": "La 'PRIMARY KEY' es el DNI del registro. Nunca se repite (ej. ID del jugador)."
    },
    {
        "id": "sql-lesson-3",
        "title": "3. DDL: ALTER / DROP",
        "desc": "A veces cambian las reglas del juego. Quizás ahora necesitamos registrar asistencias o borrar una tabla obsoleta.",
        "code": "-- Añadir nueva columna a la tabla\nALTER TABLE jugadores\nADD asistencias INT DEFAULT 0;\n\n-- Eliminar tabla (¡PELIGRO!)\n-- DROP TABLE jugadores_retirados;",
        "takeaway": "ALTER modifica la estructura sin perder datos, pero DROP volatiliza todo."
    },
    {
        "id": "sql-lesson-4",
        "title": "4. DML: INSERT",
        "desc": "Es hora de poblar las tablas. El mercado de fichajes SQL inicia introduciendo nuestros jugadores a la base de datos.",
        "code": "INSERT INTO jugadores (id, nombre, goles, posicion)\nVALUES \n(1, 'L. Yamal', 4, 'DEL'),\n(2, 'Pedri', 2, 'MED'),\n(3, 'Cubo', 5, 'MED');\n\n-- ¡Registros insertados!",
        "takeaway": "Asegúrate de que los valores coinciden exactamente en el mismo orden que las columnas especificadas."
    },
    {
        "id": "sql-lesson-5",
        "title": "5. SELECT y DISTINCT básico",
        "desc": "Traer datos específicos y descartar duplicados. Ideal para ver qué posiciones existen en nuestra base de datos sin repetirlas.",
        "code": "-- Traer posiciones únicas\nSELECT DISTINCT posicion \nFROM jugadores;\n\n-- Resultado esperado: DEL, MED, POR, DEF",
        "takeaway": "DISTINCT actúa como un filtro natural que colapsa valores repetidos."
    },
    {
        "id": "sql-lesson-6",
        "title": "6. WHERE + Filtros Completos",
        "desc": "El comando SELECT escoge las columnas y WHERE filtra las filas. Es como buscar en una plataforma de scouting a un perfil específico.",
        "code": "-- Extraer mediocentros con más de 2 goles\nSELECT nombre, goles \nFROM jugadores \nWHERE posicion = 'MED' \n  AND goles > 2;",
        "takeaway": "Puedes usar AND, OR, IN ('MED','DEL'), LIKE 'A%' para afinar búsquedas tácticas."
    },
    {
        "id": "sql-lesson-7",
        "title": "7. ORDER BY y LIMIT",
        "desc": "Ordenamiento vital para la clasificación de premios. Sacar el Top 3 y no millones de registros.",
        "code": "SELECT nombre, goles \nFROM jugadores \nORDER BY goles DESC \nLIMIT 3;",
        "takeaway": "DESC ordena de mayor a menor. LIMIT previene atascos en la red entregando solo lo pedido."
    },
    {
        "id": "sql-lesson-8",
        "title": "8. Agregaciones (COUNT, SUM, AVG, MAX, MIN)",
        "desc": "Calculadoras dentro de SQL. No devuelven las filas sueltas sino el cálculo general unificado.",
        "code": "-- ¿Cuántos goles ha metido el equipo en total? Y el media por jugador?\nSELECT \n  COUNT(nombre) AS num_jugadores,\n  SUM(goles) AS total_goles,\n  AVG(goles) AS media_goles\nFROM jugadores;",
        "takeaway": "Siempre es recomendable usar un alias (AS) para dar nombre al resultado de estas funciones matemáticas."
    },
    {
        "id": "sql-lesson-9",
        "title": "9. GROUP BY y HAVING",
        "desc": "Rompe el conjunto total en sub-grupos (ej. sumar goles agrupados por EQUIPO). WHERE filtra ANTES de agrupar, HAVING filtra DESPUÉS.",
        "code": "SELECT equipo_id, SUM(goles) AS goles_totales\nFROM jugadores\nGROUP BY equipo_id\nHAVING SUM(goles) >= 10;\n-- Equipos con 10 o más goles colectivos",
        "takeaway": "Si estás usando GROUP BY y necesitas aplicar un filtro sobre el resultado matemático, la cláusula correcta es HAVING."
    },
    {
        "id": "sql-lesson-10",
        "title": "10. Subconsultas básicas (IN, EXISTS)",
        "desc": "Poner una consulta dentro de otra consulta. Ideal para dinámicas como 'dame los jugadores de los equipos que juegan Champions'.",
        "code": "SELECT nombre \nFROM jugadores \nWHERE equipo_id IN (\n    SELECT id \n    FROM equipos \n    WHERE clasificacion_uefa = 'Champions'\n);",
        "takeaway": "Las subconsultas se envuelven entre paréntesis () y normalmente se dirigen al WHERE."
    }
]

python_exercises = [
    {
        "diff": "easy",
        "title": "1. Filtrar la Convocatoria",
        "desc": "Tienes una lista de jugadores lesionados y una lista de toda la plantilla. Escribe un código que imprima por consola solo los jugadores que SÍ están disponibles para jugar el fin de semana.",
        "default": "plantilla = ['Oblak', 'Gimenez', 'Koke', 'Llorente', 'Griezmann']\\nlesionados = ['Gimenez', 'Lemar']\\n# Tu código",
        "solution": "print('Disponibles:')\\nfor j in plantilla:\\n    if j not in lesionados:\\n        print(j)"
    },
    {
        "diff": "easy",
        "title": "2. Calcular promedio goles de lista",
        "desc": "Tienes una lista con los goles por temporada de C. Ronaldo (ej. [31, 26, 35, 34, 48]). Calcula el promedio de todos estos números.",
        "default": "goles = [31, 26, 35, 34, 48]\\n# Tu código",
        "solution": "promedio = sum(goles) / len(goles)\\nprint(f'Promedio de goles histórico: {promedio}')"
    },
    {
        "diff": "easy",
        "title": "3. Filtrar equipos con puntos > media",
        "desc": "Tienes un diccionario con puntos. Calcula la media e imprime solo los equipos que la superan.",
        "default": "puntos = {'Betis': 55, 'Sevilla': 40, 'Villarreal': 52, 'Valencia': 48}\\n# Tu código",
        "solution": "media = sum(puntos.values()) / len(puntos)\\nprint(f'Media: {media}')\\nfor eq, pts in puntos.items():\\n    if pts > media:\\n        print(eq)"
    },
    {
        "diff": "easy",
        "title": "4. Recompilar Rachas (Victorias/Derrotas)",
        "desc": "Lista de resultados ('V', 'E', 'D'). Cuenta las victorias, empates y derrotas.",
        "default": "resultados = ['V', 'V', 'E', 'D', 'V', 'E', 'D', 'V']\\n# Tu código",
        "solution": "v = resultados.count('V')\\ne = resultados.count('E')\\nd = resultados.count('D')\\nprint(f'{v} Victorias, {e} Empates, {d} Derrotas')"
    },
    {
        "diff": "mid",
        "title": "5. Promedio de Goles (Función)",
        "desc": "Dada una lista de partidos donde cada elemento es la cantidad de goles anotados por tu equipo, crea una función que calcule y devuelva la media de goles por partido.",
        "default": "def calcular_media_goles(goles):\\n    pass\\n\\npartidos_goles = [2, 0, 1, 3]",
        "solution": "def calcular_media_goles(goles):\\n    if len(goles) == 0: return 0\\n    return sum(goles)/len(goles)\\n\\nprint(calcular_media_goles([2,0,1,3]))"
    },
    {
        "diff": "mid",
        "title": "6. Generador de Puntos Ligueros",
        "desc": "Crea una función que procese un diccionario { 'Equipo': ['V', 'E', 'V'] } y devuelve un nuevo diccionario con los puntos totales. (V=3, E=1, D=0)",
        "default": "resultados = {'Madrid': ['V', 'V', 'E'], 'Osasuna': ['E', 'D', 'V']}\\n# Tu código",
        "solution": "puntos = {}\\nfor equipo, racha in resultados.items():\\n    p = racha.count('V')*3 + racha.count('E')*1\\n    puntos[equipo] = p\\nprint(puntos)"
    },
    {
        "diff": "mid",
        "title": "7. Simular próxima jornada",
        "desc": "Diccionario de puntos actual. Recibe los resultados (lista de tuples: ('EquipoA', golesA, 'EquipoB', golesB)). Actualiza la tabla de puntos.",
        "default": "clasific = {'A': 10, 'B': 8, 'C': 5, 'D': 3}\\njornada = [('A', 2, 'B', 1), ('C', 1, 'D', 1)]\\n# Tu código",
        "solution": "for loca, g_l, visi, g_v in jornada:\\n    if g_l > g_v:\\n        clasific[loca] += 3\\n    elif g_l < g_v:\\n        clasific[visi] += 3\\n    else:\\n        clasific[loca] += 1\\n        clasific[visi] += 1\\nprint(clasific)"
    },
    {
        "diff": "mid",
        "title": "8. Top 3 Goleadores CSV (Simulado)",
        "desc": "Procesa esta lista de cadenas de texto (simulando lectura de lineas file.readlines) y saca los 3 nombres con más goles.",
        "default": "lineas_csv = ['Messi,25', 'Ronaldo,24', 'Benzema,27', 'Lewandowski,30', 'Haaland,36']\\n# Tu código",
        "solution": "datos = []\\nfor l in lineas_csv:\\n    nom, gol = l.split(',')\\n    datos.append((nom, int(gol)))\\ndatos.sort(key=lambda x: x[1], reverse=True)\\nfor j in datos[:3]:\\n    print(j[0], j[1])"
    }
]

sql_exercises = [
    {
        "diff": "easy",
        "title": "1. INSERT 5 Jugadores",
        "desc": "Añade a tu base de datos de la cantera (tabla_cantera) 3 nuevos jugadores. Columnas: id, nombre, edad.",
        "default": "-- Escribe tu INSERT múltiple aquí...",
        "solution": "INSERT INTO tabla_cantera (id, nombre, edad)\\nVALUES\\n(1, 'Lamine', 16),\\n(2, 'Guiu', 18),\\n(3, 'Fort', 17);"
    },
    {
        "diff": "easy",
        "title": "2. Máximos Asistentes",
        "desc": "Tienes la tabla estadisticas_liga. Escribe una consulta SQL para obtener los nombres de los jugadores y sus asistencias, mostrando solo a los que tienen al menos 5. Ordena mayor a menor.",
        "default": "SELECT ...",
        "solution": "SELECT nombre_jugador, asistencias\\nFROM estadisticas_liga\\nWHERE asistencias >= 5\\nORDER BY asistencias DESC;"
    },
    {
        "diff": "easy",
        "title": "3. TOP 3 Máximos Goleadores",
        "desc": "Muestra solo los 3 jugadores que más goles han hecho en la tabla_goleadores. Solo columnas: nombre y goles.",
        "default": "SELECT ...",
        "solution": "SELECT nombre, goles\\nFROM tabla_goleadores\\nORDER BY goles DESC\\nLIMIT 3;"
    },
    {
        "diff": "easy",
        "title": "4. Promedio goles por equipo",
        "desc": "Usa la tabla resultados (equipo, goles). Saca el promedio de goles que anota cada equipo.",
        "default": "SELECT ...",
        "solution": "SELECT equipo, AVG(goles) as promedio\\nFROM resultados\\nGROUP BY equipo;"
    },
    {
        "diff": "mid",
        "title": "5. WHERE con múltiples condiciones",
        "desc": "Extrae de la tabla plantillas a los jugadores del 'Real Madrid' que hayan anotado más de 10 goles.",
        "default": "SELECT ...",
        "solution": "SELECT nombre\\nFROM plantillas\\nWHERE equipo = 'Real Madrid' AND goles > 10;"
    },
    {
        "diff": "mid",
        "title": "6. El Ranking de Fair Play",
        "desc": "Cruza la tabla equipos (id, nombre) con la tabla tarjetas (id_equipo, amarillas, rojas). Devuelve el nombre y el total de la suma de tarjetas amarillas y rojas, agrupado por equipo.",
        "default": "-- Usa INNER JOIN",
        "solution": "SELECT e.nombre, SUM(t.amarillas + t.rojas) AS total\\nFROM equipos e\\nINNER JOIN tarjetas t ON e.id = t.id_equipo\\nGROUP BY e.nombre\\nORDER BY total ASC;"
    },
    {
        "diff": "mid",
        "title": "7. Equipos muy activos (HAVING)",
        "desc": "Agrupa la tabla partidos_jugados por equipo, y muestra solo aquellos que tienen un COUNT de partidos mayor a 20.",
        "default": "SELECT ...",
        "solution": "SELECT equipo, COUNT(id_partido) as partidos\\nFROM partidos_jugados\\nGROUP BY equipo\\nHAVING COUNT(id_partido) > 20;"
    },
    {
        "diff": "hard",
        "title": "8. JOIN Especial: Plantilla de gala completa",
        "desc": "CONSULTA RELACIONAL CATEGORIA: Une jugadores (j) y equipos (e). Muestra: Nombre Jugador, Nombre Equipo, Escudo_pais, Puntos (de tabla clasificación c) ordenado por puntos equipo DESC y nombre ASC.",
        "default": "-- Necesitas un triple JOIN (jugadores, equipos, clasificacion)",
        "solution": "SELECT j.nombre, e.nombre, e.escudo_pais, c.puntos\\nFROM jugadores j\\nINNER JOIN equipos e ON j.equipo_id = e.id\\nINNER JOIN clasificacion c ON e.id = c.equipo_id\\nORDER BY c.puntos DESC, j.nombre ASC;"
    },
    {
        "diff": "hard",
        "title": "9. LEFT JOIN: Partidos huérfanos",
        "desc": "CONSULTA RELACIONAL CATEGORIA: Encuentra qué partidos programados (tabla programacion) no tienen estadio asignado (tabla estadios). Muestra id_partido, fecha.",
        "default": "-- Usa LEFT JOIN buscando NULLs",
        "solution": "SELECT p.id_partido, p.fecha\\nFROM programacion p\\nLEFT JOIN estadios e ON p.estadio_id = e.id\\nWHERE e.id IS NULL;"
    },
    {
        "diff": "hard",
        "title": "10. Subconsultas avanzadas: Mejores que su equipo",
        "desc": "CONSULTA RELACIONAL CATEGORIA: Extrae los jugadores (nombre, goles) que tienen MÁS GOLES que la media de la liga entera (debes usar una subconsulta que calcule la AVG(goles) de toda la liga).",
        "default": "SELECT ...",
        "solution": "SELECT nombre, goles\\nFROM jugadores\\nWHERE goles > (\\n    SELECT AVG(goles) FROM jugadores\\n);"
    },
    {
        "diff": "hard",
        "title": "11. JOIN y GROUP BY: Campeones por año",
        "desc": "CONSULTA RELACIONAL CATEGORIA: Junta titulos_equipos (equipo_id, anio_titulo) y equipos_db (id, nombre). Muestra el número de títulos totales por nombre de equipo ordenado de más laureado al que menos.",
        "default": "SELECT ...",
        "solution": "SELECT e.nombre, COUNT(t.anio_titulo) as trofeos\\nFROM equipos_db e\\nINNER JOIN titulos_equipos t ON e.id = t.equipo_id\\nGROUP BY e.nombre\\nORDER BY trofeos DESC;"
    }
]

def generate_lessons_html(lessons, lang):
    html = '<div class="lesson-accordion">\\n'
    for i, l in enumerate(lessons):
        html += f'''
        <div class="lesson-card" id="{l['id']}">
            <div class="lesson-card-header">
                <h3>{l['title']}</h3>
                <span class="lesson-toggle-icon"><i class="fa-solid fa-chevron-down"></i></span>
            </div>
            <div class="lesson-card-body">
                <p>{l['desc']}</p>
                <div class="code-wrapper">
                    <pre><code class="language-{lang}">{l['code']}</code></pre>
                </div>
                <div class="takeaway-note">
                    <strong><i class="fa-solid fa-lightbulb"></i> Clave a recordar:</strong>
                    <ul><li>{l['takeaway']}</li></ul>
                </div>
            </div>
        </div>
        '''
    html += '</div>'
    return html

def diff_class(d):
    return {"easy": "easy", "mid": "mid", "hard": "hard"}.get(d, "easy")
def diff_label(d):
    return {"easy": "Básico", "mid": "Intermedio", "hard": "Avanzado"}.get(d, "Básico")

def generate_exercises_html(exercises, lang):
    html = ''
    for i, e in enumerate(exercises):
        html += f'''
        <div class="challenge-card">
            <span class="badge badge-{diff_class(e['diff'])}">{diff_label(e['diff'])}</span>
            <h3>{e['title']}</h3>
            <p>{e['desc']}</p>
            <div class="editor-simulation">
                <textarea placeholder="{e['default']}"></textarea>
                <button class="btn execute-code-btn"><i class="fa-solid fa-play"></i> Ejecutar (Simulación)</button>
            </div>
            <div class="execution-output hidden"><pre><code>Output...</code></pre></div>
            <button class="btn btn-outline show-solution-btn">Ver Solución Explicada</button>
            <div class="solution-panel hidden">
                <pre><code class="language-{lang}">{e['solution']}</code></pre>
            </div>
        </div>
        '''
    return html

py_content = generate_lessons_html(python_lessons, 'python')
sql_content = generate_lessons_html(sql_lessons, 'sql')

py_exe = generate_exercises_html(python_exercises, 'python')
sql_exe = generate_exercises_html(sql_exercises, 'sql')

with open('C:/Users/pedro/.gemini/antigravity/scratch/PythonSQL_SportsPlatform/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replaces en html usando marcadores (regex o split)
# Para el contenido de python:
# <section id="view-content-python" ...> hasta </section>
# vamos a reconstruir el html principal:

new_html = re.sub(
    r'(<section id="view-content-python" class="view-section active">.*?<header class="view-header">.*?</header>).*?(</section>)',
    rf'\\1\\n<div class="progress-bar-container"><div class="progress-bar" style="width:0%" id="pb-py-content"></div></div>\\n{py_content}\\n\\2',
    text,
    flags=re.DOTALL
)

new_html = re.sub(
    r'(<section id="view-content-sql" class="view-section">.*?<header class="view-header">.*?</header>).*?(</section>)',
    rf'\\1\\n<div class="progress-bar-container"><div class="progress-bar" style="width:0%" id="pb-sql-content"></div></div>\\n{sql_content}\\n\\2',
    new_html,
    flags=re.DOTALL
)

new_html = re.sub(
    r'(<section id="view-exe-python" class="view-section">.*?<header class="view-header">.*?</header>).*?(</section>)',
    rf'\\1\\n<div class="progress-bar-container"><div class="progress-bar" style="width:0%" id="pb-py-exe"></div></div>\\n{py_exe}\\n\\2',
    new_html,
    flags=re.DOTALL
)

new_html = re.sub(
    r'(<section id="view-exe-sql" class="view-section">.*?<header class="view-header">.*?</header>).*?(</section>)',
    rf'\\1\\n<div class="progress-bar-container"><div class="progress-bar" style="width:0%" id="pb-sql-exe"></div></div>\\n{sql_exe}\\n\\2',
    new_html,
    flags=re.DOTALL
)

with open('C:/Users/pedro/.gemini/antigravity/scratch/PythonSQL_SportsPlatform/index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("HTML actualizado")
