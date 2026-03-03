"""
EA1 - Ingestión de Datos desde API

Descripción:
Este script implementa la etapa de extracción e ingesta de datos
desde un API público de tasas de cambio (USD como moneda base).

Flujo del proceso:
1. Conexión al API y extracción de datos en formato JSON.
2. Transformación de datos a estructura tabular con Pandas.
3. Creación y almacenamiento en base de datos SQLite.
4. Generación de archivo de muestra en formato Excel.
5. Generación de archivo de auditoría en formato .txt.
Autor: Eduard Paez
Asignatura: Infraestructura y Arquitectura para Big Data
"""

# =============================
# IMPORTACIÓN DE LIBRERÍAS
# =============================

import requests # Importación de la librería requests para hacer solicitudes HTTP a la API
import sqlite3 # Importación de sqlite3 para interactuar con la base de datos SQLite
import pandas as pd # Importación de pandas para manipular los datos y generar el archivo Excel
import os # Importación de os para manejar rutas de archivos
from datetime import datetime # Importación de datetime para registrar la fecha y hora de la extracción de datos

# =============================
# CONFIGURACIÓN DE RUTAS
# =============================

# Ruta base del proyecto (directorio donde está este script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Definición de rutas de salida
DB_PATH = os.path.join(BASE_DIR, "db", "ingestion.db")
XLSX_PATH = os.path.join(BASE_DIR, "xlsx", "ingestion.xlsx")
AUDIT_PATH = os.path.join(BASE_DIR, "static", "auditoria", "ingestion.txt")

# Endpoint del API
API_URL = "https://open.er-api.com/v6/latest/USD"

# =============================
# EXTRACCIÓN DESDE API
# =============================

response = requests.get(API_URL)
if response.status_code != 200:
    raise Exception(f"Error al conectar con el API: {response.status_code}")

data = response.json()

# Extraer diccionario de tasas de cambio
rates = data["rates"]

# Transformar estructura JSON a lista de registros para DataFrame
records = []
for currency, value in rates.items():
    records.append({
        "base_currency": "USD",
        "target_currency": currency,
        "exchange_rate": value,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

# Crear DataFrame a partir de los registros extraídos
df = pd.DataFrame(records)

print(f"Registros extraídos del API: {len(df)}")

# =============================
# ALMACENAMIENTO EN SQLITE
# =============================

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Creación de tabla analítica para almacenar las tasas de cambio
cursor.execute("""
CREATE TABLE IF NOT EXISTS exchange_rates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    base_currency TEXT,
    target_currency TEXT,
    exchange_rate REAL,
    date TEXT
)
""")

# Inserción de registros en la base de datos
df.to_sql("exchange_rates", conn, if_exists="append", index=False)

conn.commit()

# =============================
# GENERAR ARCHIVO DE MUESTRA
# =============================

sample_df = df.head(10)
sample_df.to_excel(XLSX_PATH, index=False)

# =============================
# AUDITORÍA
# =============================

# Leer datos almacenados en la base de datos para comparación
db_df = pd.read_sql_query("SELECT * FROM exchange_rates", conn)

with open(AUDIT_PATH, "w") as f:
    f.write("REPORTE DE AUDITORÍA\n")
    f.write("====================\n")
    f.write(f"Registros extraídos API: {len(df)}\n")
    f.write(f"Registros en Base de Datos: {len(db_df)}\n")

    if len(df) <= len(db_df):
        f.write("Estado: OK - Datos almacenados correctamente\n")
    else:
        f.write("Estado: ERROR - Diferencias detectadas\n")

conn.close()

print("Proceso finalizado correctamente.")