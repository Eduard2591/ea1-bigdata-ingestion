**Descripción**

Proyecto de ingesta de datos desde un API público de tasas de cambio (USD como moneda base).
Los datos son almacenados en una base de datos SQLite y se generan evidencias automáticas mediante GitHub Actions.
El proyecto implementa la primera etapa del pipeline de Big Data: Extracción e Ingesta.

**Tecnologías utilizadas**

- Python 3.10
- requests
- pandas
- sqlite3
- GitHub Actions
- SQLite

**Cómo ejecutar**

1. Clonar el repositorio
   git clone URL_DEL_REPOSITORIO
   cd NOMBRE_DEL_REPOSITORIO
2. Crear entorno virtual
   En Windows: - python -m venv venv
   venv\Scripts\activate
3. nstalar dependencias
   - pip install -r requirements.txt
4. Ejecutar el script de ingestión
   - python src/ingestion.py

**Archivos generados**

Al ejecutar el script se crean:

- src/db/ingestion.db → Base de datos SQLite
- src/xlsx/ingestion.xlsx → Archivo de muestra (10 registros)
- src/static/auditoria/ingestion.txt → Reporte de auditoría

**Automatización con GitHub Actions**

Cada push a la rama main ejecuta automáticamente el workflow definido en:
.github/workflows/bigdata.yml
El pipeline realiza:

- Conexión al API
- Extracción de datos
- nserción en SQLite
- Generación del archivo Excel
- Generación del archivo de auditoría
- Publicación de los archivos como artefactos
