import streamlit as st
import base64
from datetime import datetime

# Configuración de la página
st.set_page_config(
    page_title="Base de Datos I - Semana 3",
    page_icon="🗄️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Datos SQL embebidos
SCHEMA_SQL = """-- Schema DDL para el sistema universitario
-- Base de Datos I - Semana 3

CREATE TABLE alumno (
    alumno_id SERIAL PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    ciudad VARCHAR(60)
);

CREATE TABLE curso (
    curso_id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    creditos INT CHECK (creditos BETWEEN 1 AND 6)
);

CREATE TABLE inscripcion (
    inscripcion_id SERIAL PRIMARY KEY,
    alumno_id INT NOT NULL REFERENCES alumno(alumno_id),
    curso_id INT NOT NULL REFERENCES curso(curso_id),
    fecha DATE NOT NULL DEFAULT CURRENT_DATE
);"""

SEED_SQL = """-- Datos de prueba DML
-- Base de Datos I - Semana 3

INSERT INTO alumno (nombre, email, ciudad) VALUES
('Ana Gómez', 'ana.gomez@uni.edu', 'Medellín'),
('Luis Ríos', 'luis.rios@uni.edu', 'Bogotá'),
('Sara Díaz', 'sara.diaz@uni.edu', 'Cali');

INSERT INTO curso (nombre, creditos) VALUES
('Base de Datos I', 3),
('Programación I', 4);

INSERT INTO inscripcion (alumno_id, curso_id) VALUES 
(1, 1), (2, 1), (3, 2);"""

GUIA_PDF_CONTENT = """GUÍA DE LA SEMANA 3
Base de Datos I - Introducción a SQL

CONTENIDO:
1. DDL (Data Definition Language)
   - CREATE TABLE
   - ALTER TABLE
   - DROP TABLE

2. DML (Data Manipulation Language)
   - INSERT
   - UPDATE
   - DELETE

3. SQL Básico
   - SELECT con WHERE
   - Operadores de comparación
   - Filtros básicos

EJERCICIOS PRÁCTICOS:
- Crear esquemas de tablas
- Insertar y modificar datos
- Consultas con filtros

RECURSOS:
- PostgreSQL 17 Documentation
- pgAdmin 4

Profesor: Dr. Juan Martínez
Curso: Base de Datos I"""

# Estilos CSS personalizados - Paleta minimalista
def aplicar_estilos():
    st.markdown("""
    <style>
    /* Reset y diseño limpio */
    .main {
        background-color: #ffffff;
        padding: 2rem;
    }
    
    /* Encabezado minimalista */
    .header-universidad {
        background: linear-gradient(90deg, #4a5568 0%, #718096 100%);
        color: white;
        padding: 2rem;
        border-radius: 8px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .header-universidad h1 {
        margin: 0;
        font-size: 2rem;
        font-weight: 500;
        letter-spacing: -0.5px;
    }
    
    .header-universidad p {
        margin: 0.5rem 0 0 0;
        font-size: 1rem;
        opacity: 0.9;
    }
    
    /* Tarjetas de contenido simplificadas */
    .concepto-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 6px;
        border-left: 3px solid #4a5568;
        margin: 1rem 0;
    }
    
    .concepto-card h4 {
        color: #2d3748;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    
    .concepto-card p, .concepto-card ul {
        color: #4a5568;
        line-height: 1.6;
    }
    
    /* Ejercicios */
    .ejercicio-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    /* Código mejorado */
    .stCode {
        background-color: #f7fafc !important;
        border: 1px solid #e2e8f0 !important;
    }
    
    /* Información y alertas */
    .stInfo {
        background-color: #ebf8ff !important;
        color: #2c5282 !important;
    }
    
    .stWarning {
        background-color: #fffaf0 !important;
        color: #744210 !important;
    }
    
    .stSuccess {
        background-color: #f0fff4 !important;
        color: #22543d !important;
    }
    
    /* Botones limpios */
    .stButton > button {
        background-color: #4a5568;
        color: white;
        border: none;
        border-radius: 4px;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: background-color 0.2s;
    }
    
    .stButton > button:hover {
        background-color: #2d3748;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #4a5568;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #f8f9fa;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border: 1px solid #e2e8f0;
        border-radius: 4px;
        color: #2d3748;
    }
    
    /* Progreso */
    .stProgress > div > div > div > div {
        background-color: #4a5568;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .header-universidad h1 {
            font-size: 1.5rem;
        }
        .main {
            padding: 1rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)

# Inicializar estado de sesión
if 'progreso' not in st.session_state:
    st.session_state.progreso = {
        'resumen_leido': False,
        'demos_vistas': False,
        'ejercicios_intentados': False,
        'ejercicios_completados': [False] * 6
    }

if 'respuestas_ejercicios' not in st.session_state:
    st.session_state.respuestas_ejercicios = [''] * 6

# Funciones para cada pestaña
def mostrar_resumen():
    st.markdown("""
    <div class="header-universidad">
        <h1>Semana 3 – Introducción a SQL: Definición y Manipulación de Datos</h1>
        <p>Base de Datos I | Universidad Digital</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ### Objetivo de la Clase
    
    SQL (Structured Query Language) es el lenguaje estándar para interactuar con bases de datos 
    relacionales. En esta semana aprenderemos los comandos fundamentales de DDL para definir 
    estructuras de datos y DML para manipular la información, además de realizar consultas 
    básicas con SELECT y WHERE para recuperar datos específicos.
    """)
    
    st.markdown("### Logros Esperados")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - Crear tablas con tipos de datos apropiados y restricciones
        - Insertar, actualizar y eliminar registros
        - Realizar consultas básicas con filtros WHERE
        """)
    
    with col2:
        st.markdown("""
        - Comprender la diferencia entre DDL y DML
        - Aplicar tipos de datos de PostgreSQL correctamente
        - Escribir consultas SQL sintácticamente correctas
        """)
    
    st.divider()
    
    st.markdown("### Progreso de la Semana")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.session_state.progreso['resumen_leido'] = st.checkbox(
            "✓ Leí el resumen", 
            value=st.session_state.progreso['resumen_leido']
        )
    with col2:
        st.session_state.progreso['demos_vistas'] = st.checkbox(
            "✓ Vi las demostraciones", 
            value=st.session_state.progreso['demos_vistas']
        )
    with col3:
        st.session_state.progreso['ejercicios_intentados'] = st.checkbox(
            "✓ Intenté los ejercicios", 
            value=st.session_state.progreso['ejercicios_intentados']
        )
    
    # Calcular y mostrar progreso
    tareas_completadas = sum([
        st.session_state.progreso['resumen_leido'],
        st.session_state.progreso['demos_vistas'],
        st.session_state.progreso['ejercicios_intentados']
    ])
    
    progreso_porcentaje = (tareas_completadas / 3) * 100
    st.progress(progreso_porcentaje / 100)
    st.info(f"Progreso general: {progreso_porcentaje:.0f}% completado")

def mostrar_conceptos():
    st.markdown("## Conceptos Fundamentales")
    
    st.markdown("""
    ### ¿Qué es SQL?
    
    SQL (Structured Query Language) es el lenguaje estándar para gestionar y manipular bases 
    de datos relacionales. Fue desarrollado en los años 70 por IBM y se ha convertido en el 
    estándar de facto para trabajar con datos estructurados. SQL permite definir, manipular 
    y consultar datos de manera declarativa, es decir, especificamos qué queremos obtener, 
    no cómo obtenerlo.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="concepto-card">
        <h4>DDL (Data Definition Language)</h4>
        <p>Define y modifica la estructura de la base de datos:</p>
        <ul>
        <li><b>CREATE</b>: Crea objetos (tablas, índices, vistas)</li>
        <li><b>ALTER</b>: Modifica objetos existentes</li>
        <li><b>DROP</b>: Elimina objetos de la base de datos</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.code("""
-- Ejemplo DDL: Crear tabla
CREATE TABLE estudiante (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INT CHECK (edad >= 18)
);

-- Modificar tabla
ALTER TABLE estudiante 
ADD COLUMN email VARCHAR(150);

-- Eliminar tabla (¡CUIDADO!)
-- DROP TABLE estudiante;
        """, language='sql')
    
    with col2:
        st.markdown("""
        <div class="concepto-card">
        <h4>DML (Data Manipulation Language)</h4>
        <p>Manipula los datos dentro de las tablas:</p>
        <ul>
        <li><b>INSERT</b>: Agrega nuevos registros</li>
        <li><b>UPDATE</b>: Modifica registros existentes</li>
        <li><b>DELETE</b>: Elimina registros</li>
        <li><b>SELECT</b>: Consulta y recupera datos</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.code("""
-- Ejemplo DML: Manipular datos
INSERT INTO estudiante (nombre, edad) 
VALUES ('Juan Pérez', 20);

UPDATE estudiante 
SET edad = 21 
WHERE id = 1;

DELETE FROM estudiante 
WHERE edad < 18;

SELECT nombre, edad 
FROM estudiante 
WHERE edad >= 20;
        """, language='sql')
    
    st.divider()
    
    st.markdown("### Tipos de Datos en PostgreSQL")
    
    tipos_datos = {
        "Tipo": ["INTEGER", "NUMERIC(p,s)", "VARCHAR(n)", "TEXT", "DATE", "TIMESTAMP", "BOOLEAN"],
        "Descripción": [
            "Números enteros de -2147483648 a 2147483647",
            "Números decimales con precisión p y escala s",
            "Cadena de caracteres variable hasta n caracteres",
            "Cadena de caracteres de longitud ilimitada",
            "Fecha (año, mes, día)",
            "Fecha y hora con zona horaria",
            "Verdadero o falso"
        ],
        "Ejemplo de Uso": [
            "edad INT, cantidad INTEGER",
            "precio NUMERIC(10,2), promedio NUMERIC(3,2)",
            "nombre VARCHAR(100), codigo VARCHAR(10)",
            "descripcion TEXT, comentarios TEXT",
            "fecha_nacimiento DATE, fecha_ingreso DATE",
            "creado_en TIMESTAMP DEFAULT NOW()",
            "activo BOOLEAN DEFAULT true"
        ]
    }
    
    st.table(tipos_datos)
    
    with st.expander("Ver mejores prácticas para tipos de datos"):
        st.markdown("""
        - **INTEGER vs BIGINT**: Usa INTEGER para la mayoría de casos. BIGINT solo cuando esperes valores muy grandes.
        - **VARCHAR vs TEXT**: VARCHAR cuando tienes un límite claro, TEXT para contenido variable o largo.
        - **NUMERIC vs FLOAT**: NUMERIC para dinero o valores exactos, FLOAT para cálculos científicos.
        - **DATE vs TIMESTAMP**: DATE para fechas sin hora, TIMESTAMP cuando necesites precisión temporal.
        - **Siempre usa restricciones**: NOT NULL, CHECK, UNIQUE según corresponda.
        """)

def mostrar_demostraciones():
    st.markdown("## Demostraciones SQL")
    
    demo_tab1, demo_tab2, demo_tab3 = st.tabs(["Crear Tablas (DDL)", "Insertar/Actualizar/Eliminar (DML)", "SELECT Básica"])
    
    with demo_tab1:
        st.markdown("### Creación de Tablas - DDL")
        
        st.markdown("""
        Vamos a crear un esquema completo para un sistema universitario con tres tablas 
        relacionadas: **alumno**, **curso** e **inscripcion**.
        """)
        
        st.code(SCHEMA_SQL, language='sql')
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="Descargar schema.sql",
                data=SCHEMA_SQL,
                file_name="schema.sql",
                mime="text/plain"
            )
        
        with col2:
            with st.expander("Ver estructura resultante"):
                estructura = {
                    "Tabla": ["alumno", "alumno", "alumno", "alumno", 
                             "curso", "curso", "curso",
                             "inscripcion", "inscripcion", "inscripcion", "inscripcion"],
                    "Columna": ["alumno_id", "nombre", "email", "ciudad",
                               "curso_id", "nombre", "creditos",
                               "inscripcion_id", "alumno_id", "curso_id", "fecha"],
                    "Tipo": ["SERIAL PK", "VARCHAR(80)", "VARCHAR(120)", "VARCHAR(60)",
                            "SERIAL PK", "VARCHAR(100)", "INT",
                            "SERIAL PK", "INT FK", "INT FK", "DATE"]
                }
                st.table(estructura)
        
        st.markdown("#### Modificación de Tablas")
        st.code("""
-- Agregar nueva columna
ALTER TABLE alumno 
ADD COLUMN telefono VARCHAR(20);

-- Agregar restricción
ALTER TABLE alumno 
ADD CONSTRAINT email_valido 
CHECK (email LIKE '%@%.%');

-- Renombrar columna
ALTER TABLE alumno 
RENAME COLUMN ciudad TO ciudad_residencia;
        """, language='sql')
        
    with demo_tab2:
        st.markdown("### Manipulación de Datos - DML")
        
        st.markdown("#### INSERT - Insertar Datos")
        st.code(SEED_SQL, language='sql')
        
        st.download_button(
            label="Descargar seed.sql",
            data=SEED_SQL,
            file_name="seed.sql",
            mime="text/plain"
        )
        
        st.markdown("#### UPDATE - Actualizar Datos")
        st.code("""
-- Actualizar un registro específico
UPDATE alumno 
SET ciudad = 'Medellín' 
WHERE alumno_id = 2;

-- Actualizar múltiples registros
UPDATE curso 
SET creditos = creditos + 1 
WHERE creditos < 3;

-- Actualizar con subconsulta
UPDATE alumno 
SET ciudad = 'Bogotá' 
WHERE alumno_id IN (
    SELECT alumno_id 
    FROM inscripcion 
    WHERE curso_id = 1
);
        """, language='sql')
        
        st.markdown("#### DELETE - Eliminar Datos")
        st.code("""
-- Eliminar un registro específico
DELETE FROM inscripcion 
WHERE inscripcion_id = 3;

-- Eliminar con condición
DELETE FROM alumno 
WHERE ciudad IS NULL;

-- ⚠️ CUIDADO: Eliminar todos los registros
-- DELETE FROM curso; -- Elimina TODOS los cursos
        """, language='sql')
        
        st.warning("**Precaución**: DELETE sin WHERE elimina TODOS los registros. Siempre verifica tu condición WHERE.")
        
    with demo_tab3:
        st.markdown("### Consultas SELECT Básicas")
        
        st.markdown("#### Sintaxis Básica")
        st.code("""
-- Estructura básica de SELECT
SELECT columna1, columna2, ...
FROM tabla
WHERE condición
ORDER BY columna [ASC|DESC];
        """, language='sql')
        
        st.markdown("#### Ejemplos Prácticos")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Consulta Simple**")
            st.code("""
-- Todos los alumnos
SELECT * FROM alumno;

-- Columnas específicas
SELECT nombre, email 
FROM alumno;

-- Con alias
SELECT nombre AS "Nombre Completo",
       email AS "Correo"
FROM alumno;
            """, language='sql')
            
        with col2:
            st.markdown("**Con Filtros WHERE**")
            st.code("""
-- Filtro por igualdad
SELECT nombre, ciudad 
FROM alumno 
WHERE ciudad = 'Medellín';

-- Filtro con LIKE
SELECT nombre, email 
FROM alumno 
WHERE email LIKE '%@uni.edu';

-- Múltiples condiciones
SELECT * FROM curso 
WHERE creditos >= 4 
  AND nombre LIKE '%Datos%';
            """, language='sql')
        
        st.markdown("#### Resultados Esperados")
        
        st.markdown("**Resultado de:** `SELECT nombre, email, ciudad FROM alumno WHERE ciudad = 'Medellín';`")
        resultado_filtrado = {
            "nombre": ["Ana Gómez", "Luis Ríos"],
            "email": ["ana.gomez@uni.edu", "luis.rios@uni.edu"],
            "ciudad": ["Medellín", "Medellín"]
        }
        st.table(resultado_filtrado)
        
        with st.expander("Ver más ejemplos de resultados"):
            st.markdown("**Todos los alumnos:**")
            resultados_alumno = {
                "nombre": ["Ana Gómez", "Luis Ríos", "Sara Díaz"],
                "email": ["ana.gomez@uni.edu", "luis.rios@uni.edu", "sara.diaz@uni.edu"],
                "ciudad": ["Medellín", "Medellín", "Cali"]
            }
            st.table(resultados_alumno)
            
            st.markdown("**Cursos con 3 o más créditos:**")
            cursos = {
                "curso_id": [1, 2],
                "nombre": ["Base de Datos I", "Programación I"],
                "creditos": [3, 4]
            }
            st.table(cursos)

def mostrar_ejercicios():
    st.markdown("## Ejercicios Prácticos")
    
    st.info("Completa los siguientes ejercicios para reforzar tu aprendizaje. Marca cada uno como completado cuando termines.")
    
    ejercicios = [
        {
            "titulo": "Ejercicio 1: Crear tabla Libro",
            "enunciado": "Crea una tabla llamada 'libro' con los campos: libro_id (PK autoincremental), titulo (VARCHAR 200, NOT NULL), autor (VARCHAR 100), año_publicacion (INTEGER), categoria (VARCHAR 50).",
            "pista": "Recuerda usar SERIAL para el campo autoincremental y PRIMARY KEY para la clave primaria.",
            "plantilla": """CREATE TABLE libro (
    -- Completa aquí
    
);""",
            "solucion": """CREATE TABLE libro (
    libro_id SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    autor VARCHAR(100),
    año_publicacion INTEGER,
    categoria VARCHAR(50)
);"""
        },
        {
            "titulo": "Ejercicio 2: Insertar dos libros",
            "enunciado": "Inserta dos libros en la tabla: 'Cien años de soledad' de Gabriel García Márquez (1967, Novela) y 'El Quijote' de Miguel de Cervantes (1605, Clásico).",
            "pista": "Usa INSERT INTO con VALUES para insertar múltiples registros en una sola sentencia.",
            "plantilla": """INSERT INTO libro (titulo, autor, año_publicacion, categoria) VALUES
    -- Completa aquí
;""",
            "solucion": """INSERT INTO libro (titulo, autor, año_publicacion, categoria) VALUES
    ('Cien años de soledad', 'Gabriel García Márquez', 1967, 'Novela'),
    ('El Quijote', 'Miguel de Cervantes', 1605, 'Clásico');"""
        },
        {
            "titulo": "Ejercicio 3: Actualizar el autor de un libro",
            "enunciado": "Actualiza el autor del libro con libro_id = 2 a 'Miguel de Cervantes Saavedra' (nombre completo).",
            "pista": "Usa UPDATE con WHERE para especificar qué registro actualizar.",
            "plantilla": """UPDATE libro 
SET -- Completa aquí
WHERE -- Completa aquí;""",
            "solucion": """UPDATE libro 
SET autor = 'Miguel de Cervantes Saavedra'
WHERE libro_id = 2;"""
        },
        {
            "titulo": "Ejercicio 4: Eliminar un registro por ID",
            "enunciado": "Elimina el libro con libro_id = 3 de la tabla libro.",
            "pista": "DELETE FROM con WHERE es la sintaxis para eliminar registros específicos.",
            "plantilla": """DELETE FROM -- Completa aquí
WHERE -- Completa aquí;""",
            "solucion": """DELETE FROM libro
WHERE libro_id = 3;"""
        },
        {
            "titulo": "Ejercicio 5: SELECT con filtro por categoría",
            "enunciado": "Selecciona el título y autor de todos los libros cuya categoría sea 'Novela'.",
            "pista": "SELECT columnas FROM tabla WHERE condición.",
            "plantilla": """SELECT -- Completa aquí
FROM -- Completa aquí
WHERE -- Completa aquí;""",
            "solucion": """SELECT titulo, autor
FROM libro
WHERE categoria = 'Novela';"""
        },
        {
            "titulo": "Ejercicio 6: SELECT con filtro por rango de fechas",
            "enunciado": "Selecciona todos los libros publicados entre 1600 y 1700.",
            "pista": "Puedes usar BETWEEN o combinar >= y <= con AND.",
            "plantilla": """SELECT * FROM libro
WHERE -- Completa aquí;""",
            "solucion": """SELECT * FROM libro
WHERE año_publicacion BETWEEN 1600 AND 1700;
-- Alternativa:
-- WHERE año_publicacion >= 1600 AND año_publicacion <= 1700;"""
        }
    ]
    
    for i, ejercicio in enumerate(ejercicios):
        with st.container():
            col1, col2 = st.columns([10, 1])
            with col1:
                st.markdown(f"### {ejercicio['titulo']}")
            with col2:
                st.session_state.progreso['ejercicios_completados'][i] = st.checkbox(
                    "✓",
                    key=f"ej_{i}",
                    value=st.session_state.progreso['ejercicios_completados'][i]
                )
            
            st.markdown(f"**Enunciado:** {ejercicio['enunciado']}")
            
            with st.expander("Ver pista"):
                st.info(ejercicio['pista'])
            
            # Área de respuesta
            respuesta = st.text_area(
                "Tu respuesta:",
                value=st.session_state.respuestas_ejercicios[i] if st.session_state.respuestas_ejercicios[i] else ejercicio['plantilla'],
                height=120,
                key=f"respuesta_{i}"
            )
            st.session_state.respuestas_ejercicios[i] = respuesta
            
            if st.button(f"Ver solución", key=f"sol_{i}"):
                st.code(ejercicio['solucion'], language='sql')
            
            st.divider()
    
    # Resumen de progreso
    ejercicios_completados = sum(st.session_state.progreso['ejercicios_completados'])
    total_ejercicios = len(ejercicios)
    
    if ejercicios_completados == total_ejercicios:
        st.success(f"¡Excelente! Has completado todos los {total_ejercicios} ejercicios.")
    else:
        st.info(f"Progreso: {ejercicios_completados}/{total_ejercicios} ejercicios completados")

def mostrar_lecturas():
    st.markdown("## Lecturas y Referencias")
    
    st.markdown("""
    ### Bibliografía Fundamental
    
    Para profundizar en los conceptos vistos esta semana, se recomienda consultar las siguientes referencias:
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="concepto-card">
        <h4>Texto Principal</h4>
        <p><strong>Marqués, M. (2009).</strong> <em>Bases de datos.</em> Castelló de la Plana: 
        Publicacions de la Universitat Jaume I.</p>
        <ul>
        <li>Capítulo 3: El modelo relacional</li>
        <li>Capítulo 4: SQL - DDL</li>
        <li>Capítulo 5: SQL - DML</li>
        </ul>
        <p><small>Disponible en la biblioteca universitaria</small></p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="concepto-card">
        <h4>Texto Complementario</h4>
        <p><strong>Pulido Romero, E., Escobar Domínguez, Ó., & Núñez Pérez, J. (2019).</strong> 
        <em>Base de datos.</em> México: Grupo Editorial Patria.</p>
        <ul>
        <li>Unidad 4: Lenguaje SQL</li>
        <li>Unidad 5: DDL y DML</li>
        <li>Ejercicios prácticos al final de cada unidad</li>
        </ul>
        <p><small>Consultar en sala de lectura</small></p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    ### Material de la Cátedra
    
    - **Apuntes de clase**: Disponibles en la plataforma virtual del curso
    - **Presentaciones**: Semana 3 - SQL Fundamentals.pdf
    - **Guía de ejercicios**: Práctica SQL Básico - 50 ejercicios resueltos
    """)
    
    st.markdown("""
    ### Recursos en Línea (Referencias)
    
    Los siguientes recursos están disponibles para consulta adicional:
    
    - **PostgreSQL 17 Documentation** - Documentación oficial completa
    - **W3Schools SQL Tutorial** - Tutorial interactivo paso a paso
    - **SQLZoo** - Ejercicios prácticos en línea
    - **PostgreSQL Tutorial** - Guías específicas para PostgreSQL
    """)
    
    st.info("**Sugerencia de lectura rápida**: Para esta semana, enfócate en los capítulos de DDL y DML del texto de Marqués, y practica con los ejercicios del material de cátedra.")

def mostrar_recursos():
    st.markdown("## Recursos y Herramientas")
    
    st.markdown("### Guía Rápida de Comandos SQL")
    
    comandos_sql = {
        "Comando": [
            "CREATE TABLE", "ALTER TABLE", "DROP TABLE",
            "INSERT INTO", "UPDATE", "DELETE",
            "SELECT", "WHERE", "ORDER BY",
            "PRIMARY KEY", "FOREIGN KEY", "NOT NULL",
            "UNIQUE", "CHECK", "DEFAULT"
        ],
        "Categoría": [
            "DDL", "DDL", "DDL",
            "DML", "DML", "DML",
            "DQL", "DQL", "DQL",
            "Constraint", "Constraint", "Constraint",
            "Constraint", "Constraint", "Constraint"
        ],
        "Descripción": [
            "Crea una nueva tabla en la base de datos",
            "Modifica la estructura de una tabla existente",
            "Elimina una tabla y todos sus datos",
            "Inserta nuevos registros en una tabla",
            "Actualiza registros existentes",
            "Elimina registros de una tabla",
            "Recupera datos de una o más tablas",
            "Filtra registros según condiciones",
            "Ordena los resultados de una consulta",
            "Define la clave primaria de una tabla",
            "Establece relación con otra tabla",
            "Campo obligatorio, no puede ser nulo",
            "Valores únicos, sin duplicados",
            "Valida que se cumpla una condición",
            "Valor por defecto si no se especifica"
        ]
    }
    
    st.table(comandos_sql)
    
    # Descargar guía
    st.download_button(
        label="Descargar Guía Semana 3 (TXT)",
        data=GUIA_PDF_CONTENT,
        file_name="guia_semana3.txt",
        mime="text/plain"
    )
    
    st.divider()
    
    st.markdown("""
    ### Alternativas Online para Practicar
    
    Si aún no has instalado PostgreSQL localmente, puedes usar estas plataformas online para practicar:
    
    - **OneCompiler PostgreSQL**: Editor online con PostgreSQL integrado
    - **SQLFiddle**: Permite crear esquemas y ejecutar consultas
    - **DB Fiddle**: Soporta múltiples motores de bases de datos
    - **SQLiteOnline**: Alternativa ligera para práctica básica
    
    *Nota: Estas herramientas son útiles para práctica rápida, pero recomendamos instalar PostgreSQL 17 localmente para el desarrollo de los proyectos del curso.*
    """)
    
    st.divider()
    
    # Sección opcional de conexión
    st.markdown("### Conexión a PostgreSQL (Opcional)")
    
    st.warning("Esta sección es solo demostrativa. La conexión real requiere tener PostgreSQL instalado y configurado.")
    
    with st.expander("Ver código de ejemplo para conexión con psycopg2"):
        st.code("""
import psycopg2
from psycopg2 import sql

# Parámetros de conexión
def conectar_postgresql(host, puerto, base_datos, usuario, contraseña):
    try:
        # Establecer conexión
        conexion = psycopg2.connect(
            host=host,
            port=puerto,
            database=base_datos,
            user=usuario,
            password=contraseña
        )
        
        # Crear cursor para ejecutar consultas
        cursor = conexion.cursor()
        
        # Ejecutar consulta de prueba
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        print(f"Conectado a: {version[0]}")
        
        # Ejemplo: Ejecutar las consultas de la clase
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS prueba (
                id SERIAL PRIMARY KEY,
                mensaje VARCHAR(100)
            );
        ''')
        
        cursor.execute(
            "INSERT INTO prueba (mensaje) VALUES (%s);",
            ("Hola desde Python!",)
        )
        
        conexion.commit()
        
        # Consultar datos
        cursor.execute("SELECT * FROM prueba;")
        resultados = cursor.fetchall()
        
        for fila in resultados:
            print(fila)
        
        # Cerrar cursor y conexión
        cursor.close()
        conexion.close()
        
        return "Conexión exitosa"
        
    except Exception as e:
        return f"Error de conexión: {e}"
        """, language='python')

# Sidebar
with st.sidebar:
    # Logo placeholder minimalista
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem 1rem;">
        <div style="background: #4a5568; 
                    width: 60px; height: 60px; border-radius: 8px; 
                    margin: 0 auto; display: flex; align-items: center; 
                    justify-content: center; color: white; font-size: 1.5rem;">
            🗄️
        </div>
        <h3 style="margin-top: 1rem; color: #2d3748;">Base de Datos I</h3>
        <p style="color: #718096; font-size: 0.9rem;">Semana 3 - SQL Fundamentals</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Navegación adicional
    st.markdown("### Navegación Rápida")
    pagina_actual = st.selectbox(
        "Ir a sección:",
        ["Resumen", "Conceptos", "Demostraciones", "Ejercicios", "Lecturas", "Recursos"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    # Progreso general
    st.markdown("### Tu Progreso")
    tareas_totales = 3 + len(st.session_state.progreso['ejercicios_completados'])
    tareas_completadas = sum([
        st.session_state.progreso['resumen_leido'],
        st.session_state.progreso['demos_vistas'],
        st.session_state.progreso['ejercicios_intentados']
    ]) + sum(st.session_state.progreso['ejercicios_completados'])
    
    progreso_total = (tareas_completadas / tareas_totales) * 100
    st.progress(progreso_total / 100)
    st.caption(f"{tareas_completadas}/{tareas_totales} tareas completadas")
    
    st.divider()
    
    # Configuración de conexión (opcional)
    with st.expander("Configuración BD"):
        db_host = st.text_input("Host", value="localhost", key="db_host")
        db_puerto = st.text_input("Puerto", value="5432", key="db_puerto")
        db_nombre = st.text_input("Base de datos", value="universidad", key="db_nombre")
        db_usuario = st.text_input("Usuario", value="postgres", key="db_usuario")
        db_password = st.text_input("Contraseña", type="password", key="db_password")
        
        if st.button("Probar Conexión"):
            st.info("Conexión simulada")
    
    st.divider()
    
    # Enlaces útiles sin emojis
    st.markdown("### Enlaces Útiles")
    st.markdown("""
    - [PostgreSQL Docs](https://postgresql.org)
    - [pgAdmin](https://pgadmin.org)
    - [SQL Tutorial](https://www.w3schools.com/sql/)
    """)

# Aplicar estilos
aplicar_estilos()

# Contenido principal con pestañas
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Resumen", 
    "Conceptos", 
    "Demostraciones SQL", 
    "Ejercicios", 
    "Lecturas",
    "Recursos"
])

with tab1:
    mostrar_resumen()

with tab2:
    mostrar_conceptos()

with tab3:
    mostrar_demostraciones()

with tab4:
    mostrar_ejercicios()

with tab5:
    mostrar_lecturas()

with tab6:
    mostrar_recursos()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #718096; padding: 2rem;">
    <p>Base de Datos I - Semana 3 | Universidad Digital | 2025</p>
    <p style="font-size: 0.9rem;">Desarrollado con Streamlit para fines educativos</p>
</div>
""", unsafe_allow_html=True)